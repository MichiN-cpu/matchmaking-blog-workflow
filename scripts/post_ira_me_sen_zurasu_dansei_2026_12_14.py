"""
【男性向け】イラッとしたら目線をずらして面白く言い換える（日付枠未定・木曜枠想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_keigo_hazusu_josei_2026_12_12.py
使い方: python3 post_ira_me_sen_zurasu_dansei_2026_12_14.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "ira_me_sen_zurasu_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-14_ira-me-sen-zurasu-dansei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
k.TITLES[MD] = TITLE
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際（仮決定）
UTM = "2026-12-14-ira-me-sen-zurasu-dansei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"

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
M = "a kind-looking Japanese man in his 30s, East Asian appearance, black hair, neat smart casual jacket, " + NOPOCKET
W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"

def make_cfg():
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": MD, "slug": "2026-12-14_ira_me_sen_zurasu", "seo_slug": "ira-me-sen-zurasu", "cta_url": CTA,
        "excerpt": ("お見合いの遅刻やLINEの返信の遅れに、胸がカッと熱くなってしまう男性へ。穏やかな人が自然にやっている「目線をずらして、やさしく面白く言い換える」コツを、"
                    "心理学の研究を交えて、公認心理師の仲人が愛媛・松山で婚活中の方へお話しします。穏やかさは性格ではなく、練習できる反応パターンです。"),
        "focus_keyword": "婚活 イライラ 男性 抑え方",
        "category_ids": [CAT],
        "tag_ids": nr.tag_ids(["婚活", "仮交際", "男性心理", "心構え", "コミュニケーション", "イライラ", "ユーモア", "心理学", "素直婚", "愛媛 婚活"]),
        "related": related,
        "eyecatch_prompt": (M + " sitting at a bright cafe table by a window waiting for someone, glancing at his wristwatch with a relaxed amused smile, "
                            "coffee cup in front of him, hopeful bright eyes, wide shot"),
        "eyecatch_main_html": 'カッと熱くなった、<br><span class="accent">その3秒後。</span>',
        "eyecatch_subtitle": "――待ち合わせに遅れてきた相手を、笑って迎えられる人の頭の中",
        "eyecatch_main_size": 62,
        "body_images": [
            ("すると、胸の熱さが、すっと引いていくんだそうです。",
             M + " at a bright cafe window seat, thinking with a gentle amused smile, relaxed shoulders, natural daylight"),
            ("最初は、心のなかでこっそりつぶやくだけで大丈夫です。",
             M + " looking at his smartphone and smiling warmly with a relaxed expression, bright living room sofa, natural daylight"),
            ("そんなあなたの隣では、お相手も、ほっと肩の力が抜けて、素の笑顔を見せてくれるでしょう。",
             W + " and " + M + " sitting across from each other at a bright cafe table, laughing together naturally and comfortably, natural daylight"),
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
