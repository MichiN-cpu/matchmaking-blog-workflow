"""
【男性向け】デートを作り込みすぎない（日付枠未定・木曜枠）。Wixには下書き保存のみ（publish:false）。
ベース: post_kekkon_data_2026_12_10.py
使い方: python3 post_date_yohaku_dansei_2026_12_14.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "date_yohaku_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-14_date-yohaku-dansei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
k.TITLES[MD] = TITLE
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際（仮決定）
UTM = "2026-12-14-date-yohaku-dansei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"

# 「**今週の一歩**」を太字ノードに変換
_orig_build = k.build_nodes
def build_nodes(blocks, cta_url, images):
    nodes = _orig_build(blocks, cta_url, images)
    for n in nodes:
        if n.get("type") == "PARAGRAPH" and n["nodes"] and n["nodes"][0].get("textData", {}).get("text") == "**今週の一歩**":
            n["nodes"][0]["textData"]["text"] = "今週の一歩"
            n["nodes"][0]["textData"]["decorations"] = [{"type": "BOLD", "fontWeightValue": 700}]
    return nodes
base.build_nodes = build_nodes

NOPOCKET = "natural realistic body proportions, head proportionate to body, hands not in pockets"
W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
M = "a kind-looking Japanese man in his 30s, " + NOPOCKET

lines = [l.strip() for l in open(MD, encoding="utf-8").read().split("## 本文\n", 1)[1].split("\n")]
def line(prefix):
    hit = [l for l in lines if l.startswith(prefix)]
    assert len(hit) == 1, (prefix, len(hit))
    return hit[0]

def make_cfg():
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": MD, "slug": "2026-12-14_date_yohaku_dansei", "seo_slug": "date-yohaku-dansei", "cta_url": CTA,
        "excerpt": ("デートの計画を完璧に立てたのに、なぜか手応えがないと感じる男性へ。時間までぴったり決めると楽しさが下がるという研究や、"
                    "想定外が思い出になる理由をもとに、余白を入れる3つの工夫を、公認心理師の仲人が愛媛・松山で婚活中の方へお話しします。"),
        "focus_keyword": "デート 計画 しすぎ 男性",
        "category_ids": [CAT],
        "tag_ids": nr.tag_ids(["婚活", "仮交際", "男性心理", "デート", "コミュニケーション", "余白", "パートナーシップ", "心構え", "素直婚", "愛媛 婚活"]),
        "related": related,
        "eyecatch_prompt": (M + " driving a car in bright daylight with a relaxed gentle smile, both hands on the steering wheel, "
                            + W + " in the passenger seat looking out the window with a calm happy smile, bright clean cabin, wide shot"),
        "eyecatch_main_html": '帰りの車だけ、<br><span class="accent">なぜか静か</span>だった。',
        "eyecatch_subtitle": "――店も道順も完璧に決めたデートのあとに",
        "eyecatch_main_size": 62,
        "body_images": [
            (line("左手でも字が書けるように"),
             M + " sitting at a bright desk with a notebook and a smartphone showing a map, smiling thoughtfully as he plans a date, natural daylight"),
            (line("どちらが正しいのではなく"),
             W + " pointing happily at a cute cafe on a sunny street, and " + M + " smiling and looking at it with her, walking together, natural daylight"),
            (line("デートの帰り道、"),
             W + " and " + M + " laughing together in a car on the way home, bright natural daylight, relaxed and happy"),
        ],
    }

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    cfg = make_cfg()
    print("excerpt len:", len(cfg["excerpt"]))
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": cfg["seo_slug"]}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
