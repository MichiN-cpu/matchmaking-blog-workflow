"""冬ネイル＋一輪挿し インスタ用コラージュ（1080x1440, 3:4）
新婚旅行ネイル（make_honeymoon_nail_collage.py）と同じポラロイド重ねの形。
一輪挿しは家系図が写らないよう、棚まわりだけを切り抜いた vase_crop.jpg を使う。
"""
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
import os

DL = os.path.expanduser("~/Downloads")
D = os.path.expanduser("~/matchmaking-blog-workflow/drafts/ig_2026-12-nail-ichirinzashi")
OUT_DIR = os.path.expanduser("~/Desktop/インスタ_ネイルと一輪挿し")
SRC = {
    "hands": f"{DL}/958207110_1460970646190116_4455867116220084128_n.jpg",
    "close": f"{DL}/956293138_1700586355185739_4183916292102896240_n.jpg",
    "fold": f"{DL}/950555462_29713793668306020_2338028742522653448_n.jpg",
    "vase": f"{D}/vase_crop.jpg",
}
W, H = 1080, 1440
BG = (249, 247, 244)
INK = (92, 74, 68)
ACCENT = (205, 170, 60)  # 一輪挿しの黄色い花
MINCHO = "/System/Library/Fonts/ヒラギノ明朝 ProN.ttc"
SERIF = "/System/Library/Fonts/Supplemental/Didot.ttc"


def load(key):
    return ImageOps.exif_transpose(Image.open(SRC[key])).convert("RGB")


def crop_inner(im, frac=0.045, bottom=0.17):
    w, h = im.size
    return im.crop((int(w * frac), int(h * frac), int(w * (1 - frac)), int(h * (1 - bottom))))


def polaroid(photo, width, angle, pad=18, bottom_pad=18):
    r = width / photo.width
    photo = photo.resize((width, int(photo.height * r)), Image.LANCZOS)
    card = Image.new("RGB", (width + pad * 2, photo.height + pad + bottom_pad), "white")
    card.paste(photo, (pad, pad))
    card = card.convert("RGBA")
    sh = 30
    shadow = Image.new("RGBA", (card.width + sh * 2, card.height + sh * 2), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((sh, sh + 6, sh + card.width, sh + card.height + 6), fill=(60, 40, 30, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    shadow.alpha_composite(card, (sh, sh))
    return shadow.rotate(angle, resample=Image.BICUBIC, expand=True)


def place(canvas, img, cx, cy):
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


canvas = Image.new("RGBA", (W, H), BG + (255,))
d = ImageDraw.Draw(canvas)
t1 = ImageFont.truetype(SERIF, 64)
t2 = ImageFont.truetype(MINCHO, 34, index=0)
title = "Winter Nail & Flower"
d.text(((W - d.textlength(title, font=t1)) / 2, 58), title, font=t1, fill=INK)
sub = "ネイルの日に、一輪挿しに恋をして"
d.text(((W - d.textlength(sub, font=t2)) / 2, 150), sub, font=t2, fill=INK)
d.line(((W / 2 - 40, 210), (W / 2 + 40, 210)), fill=ACCENT, width=3)

place(canvas, polaroid(crop_inner(load("hands")), 560, 4), 345, 540)
place(canvas, polaroid(crop_inner(load("close")), 420, -5), 790, 480)
v = load("vase"); w_, h_ = v.size
v = v.crop((int(w_ * 0.18), 0, int(w_ * 0.82), int(h_ * 0.80)))
place(canvas, polaroid(v, 400, 5), 800, 930)
place(canvas, polaroid(crop_inner(load("fold")), 540, -3), 370, 1080)

f = ImageFont.truetype(MINCHO, 26, index=0)
foot = "nail by junco*"
ImageDraw.Draw(canvas).text(((W - d.textlength(foot, font=f)) / 2, H - 70), foot, font=f, fill=INK)

os.makedirs(OUT_DIR, exist_ok=True)
out = os.path.join(OUT_DIR, "インスタ_ネイルと一輪挿し.png")
canvas.convert("RGB").save(out)
print(out)
