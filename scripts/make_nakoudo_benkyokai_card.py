"""仲人さん同士の勉強会（坊ちゃんマドンナ倶楽部 12/15）インスタ用（1080x1440, 3:4）
Zoomのスクリーンショットを中央に置き、上下に文字。深緑×アイボリー×金。
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
SRC = os.path.expanduser("~/Downloads/1215坊ちゃんマドンナ倶楽部.jpg")
OUT_DIR = os.path.expanduser("~/Desktop/インスタ_仲人さんの勉強会")
W, H = 1080, 1440
IVORY = (248, 245, 236); GREEN = (38, 74, 58); GOLD = (184, 150, 82); INK = (60, 60, 55)
MINCHO = "/System/Library/Fonts/ヒラギノ明朝 ProN.ttc"
SERIF = "/System/Library/Fonts/Supplemental/Didot.ttc"

c = Image.new("RGB", (W, H), IVORY); d = ImageDraw.Draw(c)
d.rectangle((0, 0, W, 330), fill=GREEN)
f_en = ImageFont.truetype(SERIF, 40); f_t = ImageFont.truetype(MINCHO, 68, index=0)
f_s = ImageFont.truetype(MINCHO, 36, index=0); f_b = ImageFont.truetype(MINCHO, 38, index=0)
def center(y, text, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)
center(70, "Study Meeting", f_en, GOLD)
center(140, "仲人さん同士の勉強会", f_t, IVORY)
center(245, "各地の仲人さんと、オンラインで", f_s, IVORY)

im = Image.open(SRC).convert("RGB")
w, h = im.size
im = im.crop((0, int(h * 0.08), w, int(h * 0.89)))  # 上下の黒帯を少し詰める
tw = 1000; im = im.resize((tw, int(im.height * tw / im.width)), Image.LANCZOS)
y0 = 540
sh = Image.new("RGBA", (tw + 60, im.height + 60), (0, 0, 0, 0))
ImageDraw.Draw(sh).rectangle((30, 36, 30 + tw, 36 + im.height), fill=(0, 0, 0, 70))
sh = sh.filter(ImageFilter.GaussianBlur(12))
c.paste(sh, ((W - tw) // 2 - 30, y0 - 30), sh)
c.paste(im, ((W - tw) // 2, y0))
y = y0 + im.height + 70
d.line(((W / 2 - 40, y), (W / 2 + 40, y)), fill=GOLD, width=3)
for i, line in enumerate(["会員さんの笑顔のために", "仲人も、学び続けています"]):
    center(y + 50 + i * 66, line, f_b, INK)
center(H - 80, "あすなる愛媛の結婚相談所", ImageFont.truetype(MINCHO, 26, index=0), GREEN)
os.makedirs(OUT_DIR, exist_ok=True)
out = os.path.join(OUT_DIR, "インスタ_仲人さんの勉強会.png"); c.save(out); print(out)
