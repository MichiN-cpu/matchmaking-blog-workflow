"""
【特別編】2027年 新年のご挨拶（2027-01-01(金・元日) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
アイキャッチと本文1枚目は、着物みっちゃんの「にぎやかな部屋」画像（12/9作成・gpt-image-2 edit）を再利用。
ベース: post_konkatsu_rpg_2026_12_27.py
使い方: python3 post_shinnen_aisatsu_2027_01_01.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

_orig_gen = c.client.images.generate
c.client.images.generate = lambda **kw: _orig_gen(**{**kw, "model": "gpt-image-2"})
HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "shinnen_2027-01")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2027-01-01_shinnen-aisatsu.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2027-01-01-new-year-greeting"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む

def load_draft(path):
    text = open(path, encoding="utf-8").read()
    body = text.split("## 本文\n", 1)[1].split("## 画像プロンプト", 1)[0].strip()
    blocks = [b for b in body.split("\n\n") if b.strip()]
    while blocks and blocks[-1].strip() == "---":
        blocks.pop()
    return TITLE, blocks
base.load_draft = load_draft

W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
M = "a kind-looking Japanese man in his 30s, East Asian appearance, black hair"
related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
           json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]

cfg = {
    "draft_path": MD, "slug": "2027-01-01_shinnen", "cta_url": CTA,
    "excerpt": ("あけましておめでとうございます。松山と岡山を行き来しながら、瀬戸内のご縁をつなぐ仲人・中嶋美知から、2027年のご挨拶です。"
                "区切りの日に一歩が軽くなる心理学のお話と、俵万智さんの短歌に重ねた、結婚の小さなあたたかさ。今年の最初の一歩を、一緒に。"),
    "focus_keyword": "婚活 新年 愛媛",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(["婚活", "婚活マインド", "心構え", "心理学", "新年", "愛媛 婚活", "岡山", "瀬戸内"]),
    "related": related,
    "eyecatch_prompt": "(reuse existing image)",
    "eyecatch_main_html": '2027年も、<br><span class="accent">一緒に冒険を。</span>',
    "eyecatch_subtitle": "――あけましておめでとうございます｜あすなる愛媛",
    "eyecatch_main_size": 62,
    "body_images": [
        ("着物を着た私が、にぎやかなお部屋の椅子に座っている画像です。", "(reuse existing image)"),
        ("どこかでお会いできたら、とってもうれしいです😊",
         "a bright sunny view of the Seto Inland Sea in Japan with many small green islands, a white ferry crossing calm blue water, "
         "a long bridge in the distance, clear winter sky, vivid clean colors, wide landscape, no people"),
        ("結婚って、きっとそういう小さなあたたかさの積み重ねなんだと思います。",
         W + " in a cozy knit sweater and " + M + " in a warm cardigan standing together on a bright balcony on a cold winter morning, "
         "holding warm mugs of tea with visible steam, smiling at each other, soft white breath in the air, crisp natural light"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "2027-new-year-greeting"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
