"""
【男女共通】「好きなところ」を伝える／安全基地・充電基地（日曜枠想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_harvard_80nen_dansei_2026_12_14.py
使い方: python3 post_koui_hyougen_2026_12_21.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "koui_hyougen_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-19_koui-hyougen.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
k.TITLES[MD] = TITLE
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際
UTM = "2026-12-21-koui-hyougen"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"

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
        "draft_path": MD, "slug": "2026-12-21_koui_hyougen", "seo_slug": "koui-hyougen", "cta_url": CTA,
        "excerpt": ("仮交際で、相手のいいところを心の中で思っているだけになっていませんか。好意や感謝は、その人の一部分を小さく言葉にするだけで十分です。"
                    "感謝の研究や夫婦の研究をもとに、結婚後の「充電基地」につながる愛の表現の練習を、愛媛・松山の仲人がお話しします。"),
        "focus_keyword": "仮交際 好意 伝え方",
        "category_ids": [CAT],
        "tag_ids": nr.tag_ids(["婚活", "仮交際", "好意の伝え方", "感謝", "コミュニケーション", "心理学", "安全基地", "夫婦関係", "素直婚", "愛媛 婚活"]),
        "related": related,
        "eyecatch_prompt": (W + " and " + M + " sitting side by side at a bright cafe, she is telling him something kind and he is smiling a little shyly, natural daylight, warm but crisp colors, wide shot"),
        "eyecatch_main_html": '「好きなところ」、<br>まだ一度も<br><span class="accent">言っていなかったら？</span>',
        "eyecatch_subtitle": "――愛の表現の練習は、婚活から始まっています",
        "eyecatch_main_size": 54,
        "body_images": [
            (line("小さく見つけたものを、小さく言葉にする。"),
             W + " and " + M + " at a bright restaurant table, she is thanking him with a gentle smile and he looks happy, natural daylight"),
            (line("だから私は、愛の表現の練習は"),
             "a Japanese married couple in their 30s cooking together in a bright modern kitchen, chatting and smiling at each other, natural daylight, " + NOPOCKET),
            (line("一度にたくさんじゃなくていい。"),
             "a Japanese wife in her 30s welcoming her husband home at the bright entrance of their house, both smiling softly, evening warm indoor light but clean crisp colors, " + NOPOCKET),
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
