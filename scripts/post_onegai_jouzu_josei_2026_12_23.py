"""
【女性向け】「あなたのせいで」の、ひとつ手前の言葉（2026-12-23(水) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kimeru_chikara_josei_2026_12_09.py
使い方: python3 post_onegai_jouzu_josei_2026_12_23.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

# 2026-12-02: gpt-image-1.5 がAPIキーで使えなくなっていたため gpt-image-2 に切り替え
_orig_gen = c.client.images.generate
c.client.images.generate = lambda **kw: _orig_gen(**{**kw, "model": "gpt-image-2"})
HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "onegai_jouzu_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-23_onegai-jouzu-josei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-23-onegai-jouzu-josei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際（仮決定）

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
    "draft_path": MD, "slug": "2026-12-23_onegai_jouzu_josei", "cta_url": CTA,
    "excerpt": ("「あなたのせいで」と言いたくなったとき、そのまま伝えると、関係が浅いほどあなたの印象になってしまうことがあります。"
                "「察してほしい」で終わらせず、「こうしてくれるとうれしい」で終わる。Iメッセージなどの心理学をもとに、かわいくお願いする力を、公認心理師の仲人がお伝えします。"),
    "focus_keyword": "婚活 察してほしい 女性",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(["婚活", "女性心理", "コミュニケーション", "パートナーシップ", "心構え", "心理学", "NLP", "仮交際", "アサーション", "お願い上手", "愛媛 婚活"]),
    "related": related,
    "eyecatch_prompt": (W + " and a kind Japanese man in his 30s sitting across from each other at a bright cafe table, "
                        "she is smiling sweetly and tilting her head slightly as if gently asking for something, he is listening with a warm smile, "
                        "coffee cups on the table, soft bokeh background, wide shot"),
    "eyecatch_main_html": '「あなたのせいで」の、<br><span class="accent">ひとつ手前</span>の言葉',
    "eyecatch_subtitle": "――察してもらうより、かわいくお願いする力",
    "eyecatch_main_size": 58,
    "body_images": [
        (line("さっきの言葉を、こんなふうに変えてみます。"),
         W + " and a kind Japanese man in his 30s at a bright cafe table, she is gently saying something with a soft smile, he is nodding warmly, seen from the side"),
        (line("あなたは、どれが近いでしょうか。"),
         W + " sitting on a wooden bench in a green park in autumn sunshine, relaxed and quietly smiling, looking at the trees, natural light"),
        (line("ふたりでごはんを食べながら、"),
         W + " and a kind Japanese man in his 30s eating dinner together at a cozy bright home dining table, laughing together, seen from the side"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "onegai-jouzu-josei"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
