# 会員さんの近況インスタ（2026-12-22）。ご本人の写真はNGのため、30代男性は文字だけ／40代女性は撮影風景（ご本人は写らない）
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yokuaru_cards import f, MIN, MID, GOM, W, H, THEMES, spaced
from make_kimono_post import cover_crop, blur_faces, text_card, photo_card, footer
from PIL import Image, ImageDraw, ImageOps
C = THEMES['A']
U = os.path.expanduser('~/.claude/uploads/b633321f-ba6a-4c30-8d4f-30dfcf9dc7bf/')

def title_card(label, who, big, sub, path):
    img = Image.new('RGB', (W, H), C['bg']); d = ImageDraw.Draw(img)
    d.rectangle([48, 48, W-48, H-48], outline=C['acc'], width=2)
    d.rectangle([62, 62, W-62, H-62], outline=C['acc'], width=1)
    spaced(d, (W/2, 200), label, f(MIN, 44), C['ink'], 12)
    d.line([(W/2-40, 262), (W/2+40, 262)], fill=C['acc'], width=2)
    d.text((W/2, 520), who, font=f(MID, 100), fill=C['ink'], anchor='mm')
    for i, l in enumerate(big): d.text((W/2, 700+i*120), l, font=f(MID, 92), fill=C['acc'], anchor='mm')
    for i, l in enumerate(sub): d.text((W/2, 1000+i*70), l, font=f(MIN, 44), fill=C['ink'], anchor='mm')
    footer(d); img.save(path)

if __name__ == '__main__':
    O1 = os.path.expanduser('~/Desktop/インスタ画像_30代男性_プロフィール公開'); os.makedirs(O1, exist_ok=True)
    title_card('会員さんの近況', '30代男性', ['プロフィール', '公開しました'], ['ドキドキの年末年始が', 'はじまります'], f'{O1}/1_プロフィール公開.png')
    text_card('こんな方です', ['LINEのやりとりに、', 'クスッと笑える一言が', 'ぽつぽつ入ってくる', '*とても楽しい方です。', '', 'そして笑顔も、', 'ユーモアに負けないくらい', '*チャーミング。'], f'{O1}/2_こんな方です.png', size=50)

    O2 = os.path.expanduser('~/Desktop/インスタ画像_40代女性_撮影終了'); os.makedirs(O2, exist_ok=True)
    p1 = ImageOps.exif_transpose(Image.open(U+'f3de60f1-image.jpg')).convert('RGB')
    p2 = ImageOps.exif_transpose(Image.open(U+'818470a1-image.jpg')).convert('RGB')
    p2 = blur_faces(p2, [(1520, 1010, 1690, 1190)])  # 白シャツの方（スタッフさん）の顔
    photo_card(p1, 'プロフィール写真、撮影終了！', f'{O2}/1_撮影終了.png')
    text_card('こんな方です', ['とってもキュートで、', '気づかいの言葉が', 'あふれてくる方。', '', '会ったときも、撮影中も、', 'LINEでも。', '*ねぎらいや感謝の言葉が', '*毎回、自然に出てきます。', '', '女性の私でも、キュンキュン♡'], f'{O2}/2_こんな方です.png', size=46)
    photo_card(p2, 'プロのカメラマンさんにお任せ', f'{O2}/3_撮影風景.png')
    print(sorted(os.listdir(O1)), sorted(os.listdir(O2)))
