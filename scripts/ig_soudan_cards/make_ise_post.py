# 伊勢神宮 結婚報告参拝インスタ（2026-11-19参拝・12/22作成）。デザインA・写真7枚＋文字3枚
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yokuaru_cards import f, MIN, MID, GOM, W, H, THEMES, spaced
from make_kimono_post import cover_crop, blur_faces, text_card, photo_card
from PIL import Image, ImageDraw, ImageOps
C = THEMES['A']
D = os.path.expanduser('~/Downloads/')
O = os.path.expanduser('~/Desktop/インスタ画像_伊勢神宮_結婚報告参拝')
op = lambda n: ImageOps.exif_transpose(Image.open(D+n)).convert('RGB')

if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    borb = blur_faces(op('LINE_ALBUM_20261120 _1_261120_2.jpg'), [(700, 560, 805, 695)])  # 右の女性（未確認のためぼかし）
    river, sun = op('LINE_ALBUM_20261120_261120_168.jpg'), op('LINE_ALBUM_20261120_261120_253.jpg')
    pray = blur_faces(op('LINE_ALBUM_20261120_261120_177.jpg'), [(370, 860, 445, 945), (430, 925, 495, 1000)])  # スーツの2人（未確認）
    kagura, tree, torii = op('LINE_ALBUM_20261120_261120_180.jpg'), op('LINE_ALBUM_20261120_261120_236.jpg'), op('LINE_ALBUM_20261120_261120_29.jpg')
    # 1 表紙
    img = Image.new('RGB', (W, H), C['bg']); img.paste(cover_crop(kagura, W, 1000, cx=0.5), (0, 0))
    d = ImageDraw.Draw(img); d.line([(0, 1000), (W, 1000)], fill=C['acc'], width=3)
    d.text((W/2, 1130), '伊勢神宮へ、', font=f(MID, 76), fill=C['ink'], anchor='mm')
    d.text((W/2, 1240), '結婚のご報告に', font=f(MID, 76), fill=C['ink'], anchor='mm')
    d.text((W/2, 1340), '— 内宮・2026年11月 —', font=f(MIN, 34), fill=C['sub'], anchor='mm')
    img.save(f'{O}/01_表紙.png')
    photo_card(borb, '創業114年の老舗で、お支度', f'{O}/02_ボルボレッタさん.png')
    text_card('お着物と帯', ['豪華な相良刺繍の', 'お着物。', '', '丸帯には、', '*天孫降臨の絵が', '*本物の金で', '*織り込まれています。', '', '刺繍の重みに耐える', '仕立てなのだそうです。'], f'{O}/03_お着物と帯.png', size=48)
    photo_card(river, '五十鈴川のほとりで', f'{O}/04_五十鈴川.png')
    photo_card(sun, '木もれ日の中、ふたりで', f'{O}/05_木もれ日.png')
    photo_card(pray, '細やかに、ご案内いただいて', f'{O}/06_ご案内.png', cx=0.2)
    text_card('はじめて知ったこと', ['日本の成り立ち。', '一霊四魂のお話。', '', '式年遷宮には、', 'たくさんの方が関わっていて', '*一般の人も参加できる', '*機会があること。', '', '普段は聞けないお話に', '胸がいっぱいでした。'], f'{O}/07_はじめて知ったこと.png', size=46)
    photo_card(tree, '大きな木を見上げて', f'{O}/08_大木.png')
    photo_card(torii, 'これから、ふたりで', f'{O}/09_鳥居.png')
    print(sorted(os.listdir(O)))
