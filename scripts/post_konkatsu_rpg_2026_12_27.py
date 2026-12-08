"""
【男女共通】婚活が止まってる？「婚活＝RPG」って考え方（2026-12-27(日) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_focus_jibun_ga_suru_2026_12_20.py
使い方: python3 post_konkatsu_rpg_2026_12_27.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

_orig_gen = c.client.images.generate
c.client.images.generate = lambda **kw: _orig_gen(**{**kw, "model": "gpt-image-2"})
HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "konkatsu_rpg_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-27_konkatsu-rpg.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-27-konkatsu-rpg"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む（みっちゃん確定 12/9）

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
    "draft_path": MD, "slug": "2026-12-27_konkatsu_rpg", "cta_url": CTA,
    "excerpt": ("婚活が止まっていると感じている方へ。婚活はロールプレイングゲームと同じです。若さや経験、ちょっとした趣味も全部あなたのアイテム。"
                "仲人やご家族、フォトスタジオも、みんなあなたのパーティーの仲間です。最初の一歩がぐんと軽くなる考え方を、公認心理師の仲人がお伝えします。"),
    "focus_keyword": "婚活 楽しむ",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(["婚活", "婚活マインド", "心構え", "心理学", "お見合い", "仮交際", "行動力", "愛媛 婚活"]),
    "related": related,
    "eyecatch_prompt": (W + " and " + M + " walking side by side on a sunny path toward an open bright horizon, "
                        "both smiling with excited adventurous expressions, light backpacks, fresh morning light, wide shot"),
    "eyecatch_main_html": '婚活が止まってる？<br><span class="accent">「婚活＝RPG」</span>',
    "eyecatch_subtitle": "――真剣に向き合っているあなたにこそオススメしたい考え方",
    "eyecatch_main_size": 62,
    "body_images": [
        ("こういうもの、ぜんぶがアイテムなんです。",
         W + ", at a bright home table happily looking over her favorite things laid out: a camera, a book, car keys, a small handmade craft, natural daylight"),
        ("みんな、あなたのゲームの中で待機していて、そばにいて、絶賛大応援中なんです。",
         "a group of four cheerful Japanese friends in their 30s, men and women, smiling and raising coffee cups together at a bright cafe table, warm friendly atmosphere, natural daylight"),
        ("休みの朝に、「今日は何して遊ぶ？」と二人で相談できること。",
         W + " and " + M + " sitting together at a bright kitchen table on a weekend morning, looking at each other and laughing while planning the day, coffee and toast, natural light"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "konkatsu-rpg"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
