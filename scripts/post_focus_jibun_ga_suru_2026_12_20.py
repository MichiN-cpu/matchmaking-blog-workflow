"""
【男女共通】心配しながら、楽しむことはできるでしょうか？（2026-12-20(日) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kimeru_chikara_josei_2026_12_09.py
使い方: python3 post_focus_jibun_ga_suru_2026_12_20.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

# 2026-12-02: gpt-image-1.5 がAPIキーで使えなくなっていたため gpt-image-2 に切り替え
_orig_gen = c.client.images.generate
c.client.images.generate = lambda **kw: _orig_gen(**{**kw, "model": "gpt-image-2"})
HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "focus_jibun_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-20_focus-jibun-ga-suru.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-20-focus-jibun-ga-suru"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む（仮決定）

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
    "draft_path": MD, "slug": "2026-12-20_focus_jibun_ga_suru", "cta_url": CTA,
    "excerpt": ("婚活で「失敗したくない」「嫌われたくない」と考えている時間が長くなっていませんか。人は一度に1つのことにしかフォーカスできません。"
                "心理学の研究をもとに、「相手に〜されない」から「自分が〜する」へフォーカスを切り替える問いかけと習慣づくりを、公認心理師の仲人がお伝えします。"),
    "focus_keyword": "婚活 失敗したくない",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(["婚活", "婚活マインド", "心構え", "心理学", "NLP", "波長", "未来思考", "確証バイアス", "フォーカス", "愛媛 婚活"]),
    "related": related,
    "eyecatch_prompt": (W + " and a kind Japanese man in his 30s sitting at a bright cafe terrace table, both looking at each other "
                        "and laughing naturally with relaxed joyful expressions, coffee cups between them, soft bokeh city background, wide shot"),
    "eyecatch_main_html": '運のいい人だけが<br><span class="accent">気づいた一文</span>',
    "eyecatch_subtitle": "――「失敗したくない」婚活で、見えなくなるもの",
    "eyecatch_main_size": 62,
    "body_images": [
        (line("それは、フォーカスする先を間違えている"),
         W + ", sitting by a bright window in a modern cafe, looking up from a small notebook toward the window with a thoughtful gentle smile, natural light"),
        (line("ここで、うちのダーリンの言葉"),
         W + " and a kind Japanese man in his 30s walking side by side on a bright park path in autumn sunshine, both laughing naturally, seen from the side"),
        (line("帰り道に、"),
         W + ", walking along a quiet street at dusk with soft city lights, holding a coat over her arm, smiling quietly to herself with a happy look, natural light"),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "focus-jibun-ga-suru"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
