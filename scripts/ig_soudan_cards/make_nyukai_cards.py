# 「ご入会のお知らせ」インスタ画像（文字のみ・2026-12-09）。よくあるご相談デザインA（深緑×アイボリー×金・明朝）と同じ系統
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_yokuaru_cards import f, MIN, MID, GOM, W, H, THEMES, spaced
from PIL import Image, ImageDraw
def card(who, lines, path):
    c = THEMES['A']; img = Image.new('RGB', (W, H), c['bg']); d = ImageDraw.Draw(img)
    d.rectangle([48, 48, W-48, H-48], outline=c['acc'], width=2)
    d.rectangle([62, 62, W-62, H-62], outline=c['acc'], width=1)
    spaced(d, (W/2, 190), 'ご入会のお知らせ', f(MIN, 44), c['ink'], 14)
    d.line([(W/2-40, 250), (W/2+40, 250)], fill=c['acc'], width=2)
    spaced(d, (W/2, 292), 'NEW MEMBER', f(GOM, 28), c['acc'], 10)
    d.text((W/2, 500), who, font=f(MID, 110), fill=c['ink'], anchor='mm')
    d.text((W/2, 650), 'ご入会', font=f(MID, 96), fill=c['acc'], anchor='mm')
    for i, l in enumerate(lines):
        d.text((W/2, 830 + i*80), l, font=f(MID, 52), fill=c['ink'], anchor='mm')
    d.text((W/2, H-330), '— みなさん、それぞれのペースで前へ —', font=f(MIN, 34), fill=c['sub'], anchor='mm')
    d.line([(160, H-250), (W-160, H-250)], fill=c['acc'], width=1)
    spaced(d, (W/2, H-190), 'あすなる愛媛 結婚相談所', f(MIN, 40), c['ink'], 6)
    d.text((W/2, H-135), '松山市駅から徒歩3分', font=f(GOM, 28), fill=c['sub'], anchor='mm')
    img.save(path)
if __name__ == '__main__':
    O = os.path.expanduser('~/Desktop/インスタ画像_ご入会のお知らせ')
    card('30代女性', ['入会後、さっそく', '仮交際が', 'スタートしました'], f'{O}/1210_30代女性ご入会.png')
    card('30代男性', ['いま、プロフィールを', 'ていねいに準備中です'], f'{O}/1210_30代男性ご入会.png')
    print('ok')
