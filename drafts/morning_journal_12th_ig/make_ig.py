# モーニングジャーナル第12期 インスタ画像（1080x1440・縦長3:4）
from PIL import Image, ImageDraw, ImageFont
import os
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "images")
W, H = 1080, 1440
B = '/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc'
R = '/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc'
WHITE = (255, 255, 255); ACC = (246, 196, 150); SUB = (225, 228, 232)


def cover(im, cx):
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    left = int((im.width - W) * cx)
    return im.crop((left, 0, left + W, H))


def make(src, cx, lines, out):
    im = cover(Image.open(src).convert("RGB"), cx)
    # 下側に暗いグラデーション
    grad = Image.new("L", (1, H))
    for y in range(H):
        t = max(0, (y - H * 0.50) / (H * 0.50))
        grad.putpixel((0, y), int(225 * min(1, t * 1.25)))
    shade = Image.new("RGB", (W, H), (40, 38, 46))
    im = Image.composite(shade, im, grad.resize((W, H)))
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(B, 66); f2 = ImageFont.truetype(B, 44); f3 = ImageFont.truetype(R, 38)
    y = 1000
    for parts in lines:  # [(text, accent?)...]
        x = 64
        for t, acc in parts:
            d.text((x, y), t, font=f1, fill=ACC if acc else WHITE)
            x += d.textlength(t, font=f1)
        y += 92
    y += 26
    d.text((64, y), "モーニングジャーナル第12期", font=f2, fill=ACC); y += 64
    d.text((64, y), "1月13日（水）スタート｜毎朝5:45〜6:00（Zoom）", font=f3, fill=SUB); y += 56
    d.text((64, y), "100日間 1,500円（税込）・いつからでも参加OK", font=f3, fill=SUB)
    im.save(out, quality=95)
    print(out)


make(os.path.join(IMG, "2026-12-23_morning-journal-12th_eyecatch.png"), 0.80,
     [[("ゆうべのモヤモヤは、", False)], [("朝のノート", True), ("に置いてくる。", False)]],
     os.path.join(HERE, "ig_asunaru.jpg"))
make(os.path.join(IMG, "2026-12-23_morning-journal-12th_hope.png"), 0.22,
     [[("50%", True), ("できたら、", False)], [("もう完了。", False)]],
     os.path.join(HERE, "ig_office.jpg"))
