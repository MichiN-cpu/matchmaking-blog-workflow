"""
【男性向け】「趣味が合わない」が心配な男性へ（2026-12-10(木) 9:00 想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_kimeru_chikara_josei_2026_12_09.py
使い方: python3 post_shumi_awanai_dansei_2026_12_10.py     検証のみ: --verify <DRAFT_ID>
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
base.D = os.path.join(HERE, "..", "drafts", "shumi_awanai_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-10_shumi-awanai-dansei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-10-shumi-awanai-dansei"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む（不安解消・向き不向き）（仮決定）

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

W = "a kind-looking Japanese man in his 30s, East Asian appearance, black hair, neat smart casual clothes"
related = ['cb957906-b9f4-47f2-9f2f-6352923232ab', 'f226c440-936c-4ab0-9961-fcd06d19672a', '02c1c45f-9569-4010-9371-93e93447abb5']

cfg = {
    "draft_path": MD, "slug": "2026-12-10_shumi_awanai_dansei", "cta_url": CTA,
    "excerpt": ('「趣味が合わないかも」と心配で、婚活の足が止まってしまう男性へ。ゲームが好きでも大丈夫です。同じ趣味＝幸せではない理由を、心理学と仲人の実体験からお伝えします。公認心理師・仲人の中嶋美知が、愛媛・松山で婚活中の男性に向けて、プロフィールのゲームの書き方や、お見合いでの話し方のコツまでお話しします。'),
    "focus_keyword": "趣味が合わない 結婚 男性",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(['婚活', '男性心理', '趣味', 'ゲーム', 'コミュニケーション', '心構え', 'パートナーシップ', '心理学', '自己拡張', '愛媛 婚活']),
    "related": related,
    "eyecatch_prompt": ('a kind-looking Japanese man in his 30s, East Asian appearance, black hair, neat smart casual clothes, sitting on a sofa in a bright living room holding a game controller loosely in both hands, looking at the camera with a relaxed warm smile, both hands clearly visible and relaxed, NO hands in pockets, wide shot'),
    "eyecatch_main_html": '趣味が合わない？<br><span class="accent">上等</span>じゃないですか',
    "eyecatch_subtitle": '――ゲームが好きなあなたへ',
    "eyecatch_main_size": 60,
    "body_images": [
        (line('ゴールで再会したら'),
         'a beautiful Japanese woman in her 30s, East Asian appearance, black hair and a Japanese man in his 30s sitting at a bright cafe table, showing travel photos on a smartphone to each other and laughing, hands visible on the table, natural daylight'),
        (line('私のダーリンは、若い頃は'),
         'a Japanese couple in their late 50s at a cozy restaurant table, the husband talking cheerfully with expressive gestures, the wife listening with a warm gentle smile, hands visible on the table'),
        (line('あなたの目が輝いていれば'),
         'a kind-looking Japanese man in his 30s, East Asian appearance, black hair, neat smart casual clothes and a Japanese woman in her 30s sitting at a bright cafe, he is talking enthusiastically with sparkling eyes, she is smiling and listening with interest, both hands clearly visible and relaxed, NO hands in pockets'),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "shumi-awanai-dansei"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
