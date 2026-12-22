# 着付け練習＋蚤の市の着物 インスタ（2026-12-22）。デザインA（深緑×アイボリー×金・明朝）の写真入りカルーセル
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yokuaru_cards import f, MIN, MID, GOM, W, H, THEMES, spaced
from PIL import Image, ImageDraw, ImageFilter
C = THEMES['A']
U = os.path.expanduser('~/.claude/uploads/b633321f-ba6a-4c30-8d4f-30dfcf9dc7bf/')
P_KITSUKE, P_CLOSE, P_FLAT = U+'f0f7da47-image.jpg', U+'e8daa3df-image.jpg', U+'678bdf19-image.jpg'
O = os.path.expanduser('~/Desktop/インスタ画像_着物と蚤の市')

def cover_crop(im, w, h, cx=0.5, cy=0.5):
    r = max(w/im.width, h/im.height); im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    x = int((im.width-w)*cx); y = int((im.height-h)*cy)
    return im.crop((x, y, x+w, y+h))

def blur_faces(im, boxes):
    for b in boxes:
        reg = im.crop(b).filter(ImageFilter.GaussianBlur(14))
        m = Image.new('L', reg.size, 0); ImageDraw.Draw(m).ellipse([0, 0, *reg.size], fill=255)
        im.paste(reg, b[:2], m.filter(ImageFilter.GaussianBlur(4)))
    return im

def footer(d):
    d.line([(160, H-200), (W-160, H-200)], fill=C['acc'], width=1)
    spaced(d, (W/2, H-140), 'あすなる愛媛 結婚相談所', f(MIN, 36), C['ink'], 6)

def text_card(head, lines, path, size=50, note=None):
    img = Image.new('RGB', (W, H), C['bg']); d = ImageDraw.Draw(img)
    d.rectangle([48, 48, W-48, H-48], outline=C['acc'], width=2)
    d.rectangle([62, 62, W-62, H-62], outline=C['acc'], width=1)
    spaced(d, (W/2, 200), head, f(MIN, 44), C['ink'], 10)
    d.line([(W/2-40, 262), (W/2+40, 262)], fill=C['acc'], width=2)
    lh = int(size*1.85); top = max(350, 700 - lh*len(lines)/2)
    for i, l in enumerate(lines):
        col = C['acc'] if l.startswith('*') else C['ink']
        d.text((W/2, top+lh*i), l.lstrip('*'), font=f(MID if l.startswith('*') else MIN, size), fill=col, anchor='mm')
    if note: d.text((W/2, H-300), note, font=f(MIN, 32), fill=C['sub'], anchor='mm')
    footer(d); img.save(path)

def photo_card(im, caption, path, band=230, cx=0.5):
    img = Image.new('RGB', (W, H), C['bg'])
    img.paste(cover_crop(im, W, H-band, cx=cx, cy=0.45), (0, 0))
    d = ImageDraw.Draw(img)
    d.line([(0, H-band), (W, H-band)], fill=C['acc'], width=3)
    d.text((W/2, H-band/2), caption, font=f(MID, 46), fill=C['ink'], anchor='mm')
    img.save(path)

if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    flat = Image.open(P_FLAT).convert('RGB').crop((60, 80, 2576, 1932));  # 右上・左端の畳のへりを除く
    close = Image.open(P_CLOSE).convert('RGB')
    kit = blur_faces(Image.open(P_KITSUKE).convert('RGB'),
                     [(350, 735, 415, 820), (740, 885, 825, 990)])  # 左端の黒い着物＝みっちゃん本人は顔出しOK
    # 1 表紙：写真＋タイトル帯
    img = Image.new('RGB', (W, H), C['bg']); img.paste(cover_crop(flat, W, 900, cx=0.55), (0, 0))
    d = ImageDraw.Draw(img); d.line([(0, 900), (W, 900)], fill=C['acc'], width=3)
    d.text((W/2, 1040), 'タンスの着物、', font=f(MID, 76), fill=C['ink'], anchor='mm')
    d.text((W/2, 1150), '眠っていませんか？', font=f(MID, 76), fill=C['ink'], anchor='mm')
    d.text((W/2, 1270), '— 50歳から着物を楽しむ私の話 —', font=f(MIN, 34), fill=C['sub'], anchor='mm')
    img.save(f'{O}/1_表紙.png')
    text_card('よく聞くお話', ['挙式の写真を見た方から', '「着物、いいですね」と', '言っていただきます。', '', 'そして、よく聞くのが', '*「作ってもらった着物が', '*タンスの肥やしに…」', '', '本当に、もったいない！'], f'{O}/2_よく聞くお話.png', size=48)
    photo_card(kit, '着付けの練習中です', f'{O}/3_着付け練習.png')
    text_card('何歳からでも', ['私が着物を着られるように', 'なったのは、50歳を過ぎて', 'お茶を習い始めてから。', '', '*だから、何歳からでも', '*遅くありません。', '', 'おすすめは、', 'ココカラダイガクの', '「和ごころレッスン」です。'], f'{O}/4_何歳からでも.png', size=46)
    text_card('着物がなくても', ['練習用の着物なら、', '着物の古着屋さんや', '蚤の市で', '*500円から', '素敵な一枚に', '出会えます。'], f'{O}/5_着物がなくても.png', size=52)
    photo_card(close, '石手寺の蚤の市で出会いました', f'{O}/6_蚤の市の着物.png')
    text_card('お正月は', ['ブルーに、うっすらピンクの', '可愛らしい花模様の着物。', '', '帯は七夕堂さんの店主さんが', '「似合う」と選んでくれた', 'やわらかい柄のもの。', '', '*ダーリンに買ってもらいました。', '', 'お正月は、この帯をしめて', '二人でお参りに行きたいな。'], f'{O}/7_お正月は.png', size=42)
    print(sorted(os.listdir(O)))
