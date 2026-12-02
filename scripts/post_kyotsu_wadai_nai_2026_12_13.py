"""
【男女共通】共通の話題がない・お見合いで何を話せばいいか不安（2026-12-13(日) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kimeru_chikara_josei_2026_12_09.py
使い方: python3 post_kyotsu_wadai_nai_2026_12_13.py     検証のみ: --verify <DRAFT_ID>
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
base.D = os.path.join(HERE, "..", "drafts", "kyotsu_wadai_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-13_kyotsu-wadai-nai.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-13-kyotsu-wadai-nai"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "5089ac63-e2ce-4de1-b472-3512a77401af"  # お見合い（仮決定）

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
related = ['676bf3ce-1b39-4fb2-8025-4ab86b081ea1', 'cedf32a6-6ab6-4564-98a6-80fc597781c5', '2cf3dbc8-6b9d-471a-bc78-8fe3c75f4ff4']

cfg = {
    "draft_path": MD, "slug": "2026-12-13_kyotsu_wadai_nai", "cta_url": CTA,
    "excerpt": ('お見合いで共通の話題がなくて、何を話せばいいか不安な方へ。知らないからこそ聞けること、聞き方の具体例、共通すぎて口出しになる落とし穴まで、心理学の研究を交えて、愛媛・松山で婚活を応援する公認心理師・仲人の中嶋美知がお伝えします。次のお見合いが楽しみになります。'),
    "focus_keyword": "お見合い 共通の話題がない",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(['婚活', 'お見合い', '会話', 'コミュニケーション', '聞き上手', '共通の話題', '心構え', '心理学', 'NLP', '愛媛 婚活']),
    "related": related,
    "eyecatch_prompt": ('a beautiful Japanese woman in her 30s, East Asian appearance, black hair and a Japanese man in his 30s sitting across a bright cafe table at a first meeting, she leans forward with curious sparkling eyes, he talks happily, both smiling, hands visible, wide shot'),
    "eyecatch_main_html": '共通の話題が<br><span class="accent">なくても</span>大丈夫',
    "eyecatch_subtitle": '――お見合いで「何を話そう」と不安なあなたへ',
    "eyecatch_main_size": 60,
    "body_images": [
        (line('知らないなら、知っている人に聞けばいいんです。'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair listening with a bright curious expression at a cafe table, chin resting lightly on her hand, a notebook beside her, natural daylight'),
        (line('ニコニコしながら聞いて、「わあ、すごいね」と思ったら、そのまま伝える。'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair and a Japanese man in his 30s at a bright cafe, he gestures enthusiastically while talking, she listens with a delighted smile, hands visible'),
        (line('ゴルフ場で、夫婦ふたりでラウンドしているのを、よく見かけるそうです。'),
         'a Japanese couple in their 50s walking together on a sunny green golf course, the wife smiling relaxed and happy, the husband laughing, bright blue sky'),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "kyotsu-wadai-nai"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
