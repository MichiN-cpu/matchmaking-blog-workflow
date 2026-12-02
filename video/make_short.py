"""
ブログ→縦長ショート動画（9:16）を自動生成する試作スクリプト（2026-12-02）。
台本JSON（segments: text / visual）→ OpenAI TTSで1文ずつ音声 → 画像＋字幕のフレーム → ffmpegで結合。
使い方: python3 make_short.py <台本.json> <出力.mp4>
visual の書き方:
  {"image": "画像パス"}                              … 横長画像を中央に、背景はぼかし
  {"card": ["大きい文字", "小さい文字"]}              … 文字だけのカード
  {"end": "実写写真パス"}                             … 締めのカード
"""
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from openai import OpenAI
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1080, 1920
FONT_B = "/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc"
FONT_R = "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc"
GREEN, IVORY, GOLD = (31, 77, 58), (250, 246, 236), (196, 160, 82)

def font(path, size): return ImageFont.truetype(path, size)

def wrap(text, f, maxw, draw):
    # 句読点・閉じかっこを行頭に置かない（ぶら下げ）。「、」の直後で折れるなら優先する
    NG = "。、」』）！？…ー"
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=f) > maxw and ch not in NG:
            cut = cur.rfind("、")
            if cut >= len(cur) * 0.6:
                lines.append(cur[:cut + 1]); cur = cur[cut + 1:] + ch
            else:
                lines.append(cur); cur = ch
        else:
            cur += ch
    if cur: lines.append(cur)
    return lines

def outlined(draw, xy, text, f, fill, stroke=(0, 0, 0), sw=6, anchor="mm"):
    draw.text(xy, text, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)

def base_from_image(path):
    im = Image.open(path).convert("RGB")
    bg = im.resize((int(im.width * H / im.height), H)).crop((0, 0, W, H)) if im.width / im.height < W / H else \
         im.resize((int(im.width * H / im.height), H))
    l = (bg.width - W) // 2
    bg = bg.crop((l, 0, l + W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.35)
    fg = im.resize((W, int(im.height * W / im.width)))
    bg.paste(fg, (0, 560))
    return bg

def card(big, small):
    im = Image.new("RGB", (W, H), IVORY); d = ImageDraw.Draw(im)
    d.rectangle((60, 520, W - 60, 1260), outline=GOLD, width=4)
    fb = font(FONT_B, 110)
    lines = big.split("\n")
    y = 780 - (len(lines) - 1) * 70
    for ln in lines:
        d.text((W // 2, y), ln, font=fb, fill=GREEN, anchor="mm"); y += 140
    if small:
        d.text((W // 2, 1150), small, font=font(FONT_R, 48), fill=(90, 90, 90), anchor="mm")
    return im

def end_card(photo):
    im = Image.new("RGB", (W, H), GREEN); d = ImageDraw.Draw(im)
    p = Image.open(photo).convert("RGB"); s = 560 / p.width
    p = p.resize((560, int(p.height * s)))
    p = p.crop((0, 0, 560, min(p.height, 620)))
    im.paste(p, ((W - 560) // 2, 430))
    d.text((W // 2, 1150), "あすなる愛媛の結婚相談所", font=font(FONT_B, 62), fill=IVORY, anchor="mm")
    d.text((W // 2, 1240), "松山市駅から徒歩3分", font=font(FONT_R, 46), fill=IVORY, anchor="mm")
    d.text((W // 2, 1330), "asunaru.jp", font=font(FONT_B, 54), fill=GOLD, anchor="mm")
    return im

def frame(seg, title, idx, total):
    v = seg["visual"]
    if "image" in v: im = base_from_image(v["image"])
    elif "card" in v: im = card(*v["card"])
    else: im = end_card(v["end"])
    d = ImageDraw.Draw(im)
    # 上部タイトル帯
    d.rectangle((0, 0, W, 330), fill=GREEN)
    ft = font(FONT_B, 64)
    for i, ln in enumerate(title.split("\n")):
        d.text((W // 2, 120 + i * 95), ln, font=ft, fill=IVORY, anchor="mm")
    # 字幕
    fs = font(FONT_B, 58)
    lines = []
    for part in seg.get("sub", seg["text"]).split("\n"):   # sub があれば、その改行どおりに表示
        lines += wrap(part, fs, W - 140, d)
    y = 1500 if "end" not in v else 1560
    for ln in lines:
        outlined(d, (W // 2, y), ln, fs, (255, 255, 255)); y += 84
    # 進捗バー
    d.rectangle((0, H - 14, int(W * (idx + 1) / total), H), fill=GOLD)
    return im

def run(spec_path, out_path):
    spec = json.load(open(spec_path, encoding="utf-8"))
    work = os.path.abspath(os.path.splitext(out_path)[0] + "_work"); os.makedirs(work, exist_ok=True)
    client = OpenAI()
    segs = spec["segments"]; clips = []
    for i, seg in enumerate(segs):
        wav = os.path.join(work, f"{i:02d}.mp3")
        if not os.path.exists(wav):
            with client.audio.speech.with_streaming_response.create(
                    model=spec.get("tts_model", "gpt-4o-mini-tts"), voice=spec.get("voice", "coral"),
                    input=seg["text"], instructions=spec.get("voice_instructions", "")) as r:
                r.stream_to_file(wav)
        png = os.path.join(work, f"{i:02d}.png")
        frame(seg, spec["title"], i, len(segs)).save(png)
        mp4 = os.path.join(work, f"{i:02d}.mp4")
        pad = 0.25
        subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav,
                        "-filter_complex", f"[0:v]scale=1080:1920,format=yuv420p[v];[1:a]atempo={spec.get('tempo', 1.0)},apad=pad_dur={pad}[a]",
                        "-map", "[v]", "-map", "[a]", "-shortest", "-r", "30", "-c:v", "libx264", "-preset", "medium",
                        "-tune", "stillimage", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", mp4], check=True)
        clips.append(mp4)
    lst = os.path.join(work, "list.txt")
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    "-movflags", "+faststart", out_path], check=True)
    print("OK", out_path)

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
