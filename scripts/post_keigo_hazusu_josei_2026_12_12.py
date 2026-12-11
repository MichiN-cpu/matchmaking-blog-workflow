"""
【女性向け】仮交際で、敬語はいつ外す？（日付枠未定・水曜枠想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kekkon_data_2026_12_10.py
使い方: python3 post_keigo_hazusu_josei_2026_12_12.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "keigo_hazusu_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-12_keigo-hazusu-josei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
k.TITLES[MD] = TITLE
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際（仮決定）
UTM = "2026-12-12-keigo-hazusu-josei"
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
        "draft_path": MD, "slug": "2026-12-12_keigo_hazusu_josei", "seo_slug": "keigo-hazusu-josei", "cta_url": CTA,
        "excerpt": ("仮交際で敬語をいつやめるか迷う女性へ。「馴れ馴れしいと思われたら…」と怖くなる気持ちに寄り添いながら、"
                    "敬語がつくる小さな距離と、話し言葉に近づける5つのステップを、公認心理師の仲人が自分の体験を交えて愛媛・松山で婚活中の方へお話しします。"),
        "focus_keyword": "仮交際 敬語 いつ外す",
        "category_ids": [CAT],
        "tag_ids": nr.tag_ids(["婚活", "仮交際", "女性心理", "コミュニケーション", "敬語", "タメ口", "パートナーシップ", "心構え", "素直婚", "愛媛 婚活"]),
        "related": related,
        "eyecatch_prompt": (W + " smiling warmly and typing a message on her smartphone at a bright cafe table by a window, relaxed shoulders, "
                            "coffee cup beside her, soft bokeh background, wide shot"),
        "eyecatch_main_html": 'お礼のLINEから、<br><span class="accent">もう敬語をやめていました。</span>',
        "eyecatch_subtitle": "――仮交際で「馴れ馴れしいかな」と迷うあなたへ",
        "eyecatch_main_size": 58,
        "body_images": [
            (line("左手でも書く練習ができるように"),
             W + " sitting on a bright sofa holding her smartphone, thoughtful face turning into a gentle relaxed smile, natural daylight"),
            (line("「この人と親しくなると"),
             W + " and " + M + " sitting across from each other at a bright cafe table, laughing together naturally and comfortably, natural daylight"),
            (line("休みの日にソファで"),
             W + " and " + M + " sitting side by side on a cozy bright sofa at home laughing together over a cup of tea, relaxed and close, natural daylight"),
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
