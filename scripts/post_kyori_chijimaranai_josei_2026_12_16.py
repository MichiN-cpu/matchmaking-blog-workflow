"""
【女性向け】仮交際で距離が縮まらない人へ・年末キャンペーン開始日（2026-12-16(水) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kimeru_chikara_josei_2026_12_09.py
使い方: python3 post_kyori_chijimaranai_josei_2026_12_16.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr
HERE = os.path.dirname(os.path.abspath(__file__))

import base64
def _gen(prompt, local_path, _m="gpt-image-2"):
    if os.path.exists(local_path):
        return local_path
    print("[%s] generating:" % _m, os.path.basename(local_path))
    resp = c.client.images.generate(model=_m, prompt=prompt, size="1536x1024", quality="high", n=1)
    open(local_path, "wb").write(base64.b64decode(resp.data[0].b64_json))
    return local_path
base.generate_image = _gen
base.D = os.path.join(HERE, "..", "drafts", "kyori_chijimaranai_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-16_kyori-chijimaranai-josei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-16-kyori-chijimaranai-josei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む（12/2 入会前の女性向けに変更）

def load_draft(path):
    text = open(path, encoding="utf-8").read()
    body = text.split("## 本文\n", 1)[1].split("## 画像プロンプト", 1)[0].strip()
    blocks = [b for b in body.split("\n\n") if b.strip()]
    while blocks and blocks[-1].strip() == "---":
        blocks.pop()
    return TITLE, blocks
base.load_draft = load_draft

lines = [l.strip() for l in open(MD, encoding="utf-8").read().split("## 本文\n", 1)[1].split("\n")]
def line(prefix):
    hit = [l for l in lines if l.startswith(prefix)]
    assert len(hit) == 1, (prefix, len(hit))
    return hit[0]

W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
related = ['dc83004f-cf6d-47c6-b804-b8b580d79894', '6f938ec5-c7e0-4c33-b3a9-cb6da95bb66c', '64073f78-40d4-4695-ad8c-053ae2ff910e']

cfg = {
    "draft_path": MD, "slug": "2026-12-16_kyori_chijimaranai_josei", "cta_url": CTA,
    "excerpt": ('いいなと思う人と出会っても、なぜか距離が縮まらないまま終わってしまう。その理由は「どう思われているか」に向いた矢印かもしれません。恐れの種をゆるめてから婚活を始める考え方を、愛媛・松山の公認心理師・仲人の中嶋美知がお伝えします。年末のスタートダッシュキャンペーンのご案内もあります。'),
    "focus_keyword": "恋愛 距離が縮まらない 女性",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(['婚活', '自己肯定感', '女性心理', '心構え', '心理学', '愛着', '拒絶不安', 'TFT', 'NLP', '愛媛 婚活']),
    "related": related,
    "eyecatch_prompt": ('a beautiful Japanese woman in her 30s, East Asian appearance, black hair sitting at a bright cafe window seat on a date, looking toward a man partly out of frame with a soft thoughtful look that turns into a gentle smile, wide shot'),
    "eyecatch_main_html": 'いい人なのに、<br><span class="accent">距離が縮まらない</span>',
    "eyecatch_subtitle": '――「どう思われているか」の矢印を、変えてみませんか',
    "eyecatch_main_size": 54,
    "body_images": [
        (line('好かれているかな。愛されているかな。'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair at a bright cafe, gazing at her coffee cup with a thoughtful but hopeful expression, natural daylight'),
        (line('種が、ゆるんでくると、意識が「どう思われるか」から、少しずつ離れていきます。'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair outdoors in a bright park, relaxed shoulders, breathing deeply with a calm bright smile, sunlight'),
        (line('自分も楽しんでいると、その楽しさは、言葉、声、リズム、目の輝き、表情、顔色、身振りから、お相手に伝わります。'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair and a kind Japanese man in his 30s walking side by side along a bright seaside promenade, both laughing naturally, seen from the side'),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "kyori-chijimaranai-josei"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
