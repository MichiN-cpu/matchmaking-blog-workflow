"""
【女性向け】お土産選び、迷いすぎていませんか？（2026-12-09(水) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_jinsei_graph_josei_2026_12_02.py
使い方: python3 post_kimeru_chikara_josei_2026_12_09.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr
HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "kimeru_chikara_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-09_kimeru-chikara-josei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-09-kimeru-chikara-josei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "ce3b3deb-a05e-4093-a1a3-aa657693da8d"  # 30代婚活（男女・悩み別）（仮決定）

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
related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
           json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]

cfg = {
    "draft_path": MD, "slug": "2026-12-09_kimeru_chikara_josei", "cta_url": CTA,
    "excerpt": ("お土産がなかなか決められない。そんな「あるある」の奥には、がっかりされたくないという恐れが隠れているかもしれません。"
                "心理学の研究をもとに、自分基準で決める練習と、気持ちにも時間にも余裕のある婚活へのシフトを、公認心理師の仲人がお伝えします。"),
    "focus_keyword": "婚活 忙しい 時間がない",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(["婚活", "女性心理", "決める力", "自分基準", "忙しい婚活", "完璧主義", "心構え", "心理学", "NLP", "愛媛 婚活"]),
    "related": related,
    "eyecatch_prompt": (W + ", in a bright modern souvenir shop, holding two different gift boxes, one in each hand, "
                        "tilting her head with a cute puzzled but cheerful expression, shelves of colorful gift boxes behind her, wide shot"),
    "eyecatch_main_html": 'お土産選び、<br><span class="accent">迷いすぎて</span><br>いませんか？',
    "eyecatch_subtitle": "――即決できる人が持っている「自分基準」",
    "eyecatch_main_size": 58,
    "body_images": [
        (line("「この3つを満たしていればOK」"),
         W + ", at a bright cafe table writing three short lines in a small notebook with a pen, confident calm smile, no readable text"),
        (line("不安は性格ではなく、反応パターンです。"),
         W + ", office worker in a bright modern office at dusk, closing her laptop with a relieved smile, picking up her smartphone, natural light"),
        (line("週末の予定を「ここに行こう」"),
         W + " and a kind Japanese man in his 30s walking side by side along a bright seaside promenade on a sunny weekend morning, both laughing naturally, seen from the side"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "omiyage-kimeru-chikara-josei"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
