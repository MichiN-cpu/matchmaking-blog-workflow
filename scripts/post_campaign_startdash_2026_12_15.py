"""
【特別編】2027年 婚活スタートダッシュキャンペーン告知（2026-12-15(火) 9:00 想定・受付は12/16〜）。Wixには下書き保存のみ（publish:false）。
ベース: post_kyori_chijimaranai_josei_2026_12_16.py
使い方: python3 post_campaign_startdash_2026_12_15.py     検証のみ: --verify <DRAFT_ID>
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
base.D = os.path.join(HERE, "..", "drafts", "campaign_startdash_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-15_campaign-startdash.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
UTM = "2026-12-15-campaign-startdash"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む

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
related = ["771006c5-5963-457e-b7c9-cdf514e0a0ac",   # 57歳仲人、婚活始めました。（第1話）
           "1e4d8345-f803-4522-b7d8-37cf8dbbb1dc",   # 同（第2話）
           "02c1c45f-9569-4010-9371-93e93447abb5"]   # 別居婚

cfg = {
    "draft_path": MD, "slug": "2026-12-15_campaign_startdash", "cta_url": CTA,
    "excerpt": ('57歳で婚活を始め、この秋に再婚した仲人・中嶋美知から、年末のキャンペーンのお知らせです。公認心理師のカウンセリング3回、自分で心を整えるセルフケア、はじめてのデートまで回数無制限のご相談。12/16〜1/15に無料相談をお申し込みの方、先着3名さまです。'),
    "focus_keyword": "結婚相談所 キャンペーン 愛媛",
    "category_ids": [CAT],
    "tag_ids": nr.tag_ids(['婚活', '愛媛 婚活', '公認心理師', 'TFT', 'NLP', '心構え', '自己肯定感', 'お見合い', '再婚', 'キャンペーン']),
    "related": related,
    "eyecatch_prompt": (W + ' in an elegant soft white dress, walking with relaxed confidence through a bright modern hotel lobby on her way to an omiai meeting, gentle bright smile, morning daylight through large windows, wide shot'),
    "eyecatch_main_html": 'お見合いの日には、<br><span class="accent">自信のある私で。</span>',
    "eyecatch_subtitle": '――2027年 婚活スタートダッシュキャンペーン｜先着3名さま',
    "eyecatch_main_size": 56,
    "body_images": [
        (line('そう思って、今年の年末は、私だからこそお渡しできる特典をご用意しました。'),
         W + ' at a bright cafe window seat, writing goals for the new year in a notebook, hopeful calm smile, natural daylight'),
        (line('婚活が終わったあとも、結婚生活でずっと使える一生ものの技術です。'),
         W + ' standing by a bright window at home, eyes gently closed, taking a calm deep breath with relaxed shoulders, peaceful smile, morning sunlight'),
        (line('「こんな私で会いに行きたい」を一緒に描いて、自信を持ってデートの日を迎えられるように整えます。'),
         W + ' walking along a bright seaside promenade toward a date, looking ahead with a confident bright smile, light breeze in her hair, seen from the side'),
    ],
}

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": "startdash-campaign-2027"}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
