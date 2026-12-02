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
# 2026-12-02 v2：みっちゃん「地味・相談所らしくない」→ ロゴのコーラルピンク＋丸ゴシックに変更
FONT_B = "/System/Library/Fonts/ヒラギノ丸ゴ ProN W4.ttc"
FONT_R = "/System/Library/Fonts/ヒラギノ丸ゴ ProN W4.ttc"
CORAL, PINK_BG, ROSE, WHITE = (238, 108, 96), (255, 240, 236), (196, 74, 82), (255, 255, 255)
SERIES = "あすなる愛媛の結婚相談所｜婚活ひとこと"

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
    bg = Image.blend(bg, Image.new("RGB", (W, H), PINK_BG), 0.55)
    fg = im.resize((W, int(im.height * W / im.width)))
    bg.paste(fg, (0, 600))
    return bg

def card(big, small):
    im = Image.new("RGB", (W, H), PINK_BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle((70, 520, W - 70, 1260), radius=60, fill=WHITE, outline=CORAL, width=6)
    fb = font(FONT_B, 116)
    lines = big.split("\n")
    y = 800 - (len(lines) - 1) * 72
    for ln in lines:
        d.text((W // 2, y), ln, font=fb, fill=ROSE, anchor="mm", stroke_width=3, stroke_fill=ROSE); y += 150
    if small:
        d.text((W // 2, 1160), small, font=font(FONT_R, 50), fill=CORAL, anchor="mm", stroke_width=1, stroke_fill=CORAL)
    return im

def end_card(photo):
    im = Image.new("RGB", (W, H), PINK_BG); d = ImageDraw.Draw(im)
    p = Image.open(photo).convert("RGB").resize((520, 520))
    mask = Image.new("L", (520, 520), 0); ImageDraw.Draw(mask).ellipse((0, 0, 520, 520), fill=255)
    d.ellipse((W // 2 - 272, 438, W // 2 + 272, 982), fill=CORAL)
    im.paste(p, ((W - 520) // 2, 450), mask)
    d.text((W // 2, 1110), "チャンネル登録してね ♡", font=font(FONT_B, 80), fill=ROSE, anchor="mm", stroke_width=3, stroke_fill=ROSE)
    d.text((W // 2, 1215), "あすなる愛媛の結婚相談所", font=font(FONT_B, 52), fill=CORAL, anchor="mm", stroke_width=1, stroke_fill=CORAL)
    d.text((W // 2, 1290), "松山市駅から徒歩3分", font=font(FONT_R, 42), fill=CORAL, anchor="mm")
    return im

def frame(seg, title, idx, total):
    v = seg["visual"]
    if "image" in v: im = base_from_image(v["image"])
    elif "card" in v: im = card(*v["card"])
    else: im = end_card(v["end"])
    d = ImageDraw.Draw(im)
    # 上部タイトル帯
    d.rectangle((0, 0, W, 380), fill=CORAL)
    d.rounded_rectangle((150, 50, W - 150, 120), radius=35, fill=WHITE)
    d.text((W // 2, 86), SERIES, font=font(FONT_B, 38), fill=CORAL, anchor="mm", stroke_width=1, stroke_fill=CORAL)
    ft = font(FONT_B, 70)
    for i, ln in enumerate(title.split("\n")):
        d.text((W // 2, 200 + i * 95), ln, font=ft, fill=WHITE, anchor="mm", stroke_width=2, stroke_fill=WHITE)
    # 字幕
    fs = font(FONT_B, 58)
    lines = []
    for part in seg.get("sub", seg["text"]).split("\n"):   # sub があれば、その改行どおりに表示
        lines += wrap(part, fs, W - 140, d)
    y = 1500 if "end" not in v else 1560
    for ln in lines:
        outlined(d, (W // 2, y), ln, fs, WHITE, stroke=ROSE, sw=8); y += 84
    # 進捗バー
    d.rectangle((0, H - 16, int(W * (idx + 1) / total), H), fill=CORAL)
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
