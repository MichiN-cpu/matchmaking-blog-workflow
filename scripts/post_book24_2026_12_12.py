"""
本『24 今日1日に集中する力』ネタ2本（2026-12-12作成・日付枠未定）。Wixには下書き保存のみ（publish:false）。
  mayoi : 【女性向け】仮交際の迷い×コイン投げ研究
  shuu1 : 【男性向け】交際中の関わり方×親切・挨拶の研究
ベース: post_kekkon_data_2026_12_10.py
使い方: python3 post_book24_2026_12_12.py mayoi|shuu1     検証のみ: --verify <mayoi|shuu1> <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "book24_2026-12")
os.makedirs(base.D, exist_ok=True)
CAT_KARIKOUSAI = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際（仮決定）
NOPOCKET = "natural realistic body proportions, head proportionate to body, hands not in pockets"
W30 = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
M30 = "a kind-looking Japanese man in his 30s, " + NOPOCKET
OM = base.OMIAI_STYLE

CFGS = {
 "mayoi": {
    "md": "draft_2026-12-12_karikousai-mayoi-ugoku-josei.md", "cat": CAT_KARIKOUSAI,
    "slug": "2026-12-12_karikousai_mayoi_ugoku", "seo_slug": "karikousai-mayoi-ugoku",
    "utm": "2026-12-12-karikousai-mayoi-ugoku",
    "excerpt": ("仮交際で「この人でいいのかな」と迷って止まっている女性へ。コイン投げで人生の迷いを決めた人たちを半年後に調べた研究と、"
                "「ドキドキ」を「ワクワク」と呼び替える実験から、迷いは真剣さの証であること、決め方より決めたあとの動き方が大切なことを、"
                "公認心理師の仲人が愛媛・松山で婚活中の方へお話しします。"),
    "focus_keyword": "仮交際 迷う この人でいいのか",
    "tags": ["婚活", "仮交際", "女性心理", "心構え", "迷い", "心理学", "素直婚", "愛媛 婚活", "NLP"],
    "eyecatch_prompt": W30 + " smiling brightly at a sunny cafe terrace, playfully flipping a coin into the air with her thumb, hopeful bright eyes, wide shot",
    "eyecatch_main_html": '表が出たら、動く。<br>コイン投げで人生を決めた<br><span class="accent">人たちの、半年後。</span>',
    "eyecatch_subtitle": "――仮交際で「この人でいいのかな」が止まらないあなたへ",
    "eyecatch_main_size": 54,
    "body_images": [
        ("パターンなら、動き方を少しずつ変えていけます。",
         W30 + " sitting at a bright cafe window seat with a smartphone, thoughtful face turning into a gentle hopeful smile, natural daylight"),
        ("見てほしいのは、決め方より、決めたあとの動き方です。",
         W30 + " walking forward on a sunny city street with a light step and a happy confident smile, wide shot"),
        ("そんなふうに、迷いが、相手を知っていく楽しみに変わっていきます。",
         W30 + " and " + M30 + " sitting side by side at a bright cafe, she is smiling and looking at him with curiosity, he is smiling, seen from the side"),
    ],
 },
 "shuu1": {
    "md": "draft_2026-12-12_koukan-shuu1nichi-dansei.md", "cat": CAT_KARIKOUSAI,
    "slug": "2026-12-12_koukan_shuu1nichi", "seo_slug": "koukan-shuu1nichi",
    "utm": "2026-12-12-koukan-shuu1nichi",
    "excerpt": ("毎日「おはよう」「おやすみ」を送っているのに手応えがない、仮交際・交際中の男性へ。スクールバスの運転手の挨拶の研究と、"
                "親切は毎日散らすより1日にまとめたほうが幸福度が上がった研究から、お見合いの「こんにちは」、デートの「ありがとう」、"
                "週に1日の特別な気づかいまで、公認心理師の仲人が愛媛・松山で婚活中の方へお話しします。"),
    "focus_keyword": "交際中 LINE おはよう 好印象",
    "tags": ["婚活", "仮交際", "男性心理", "LINE", "コミュニケーション", "心構え", "挨拶", "好意の返報性", "心理学", "素直婚", "愛媛 婚活"],
    "eyecatch_prompt": M30 + " relaxing on a bright sofa smiling gently with shoulders down, holding a smartphone loosely, bright living room, wide shot",
    "eyecatch_main_html": '毎日マメに連絡しているのに、<br>なぜか手応えがなくて、<br><span class="accent">ぐったりする。</span>',
    "eyecatch_subtitle": "――スクールバスの運転手が「こんにちは」と言った日、生徒に起きたこと",
    "eyecatch_main_size": 54,
    "body_images": [
        ("挨拶は、「私はあなたの味方ですよ」という、いちばん小さな合図なんですね。",
         "a Japanese man in his 30s and a Japanese woman in her 30s greeting each other with a smile and a slight bow at a bright hotel lounge, " + OM + NOPOCKET),
        ("パターンなら、少しずつ組み替えていけます。",
         M30 + " sitting at a bright home desk typing a message on his smartphone, relaxed shoulders and a gentle smile, natural daylight"),
        ("週に1日の特別な日に、「覚えていてくれたんだ」と笑ってもらえる。",
         W30 + " and " + M30 + " having dinner at a bright restaurant, she is smiling happily and touched, he is smiling kindly, seen from the side"),
    ],
 },
}


def make_cfg(name):
    x = CFGS[name]
    path = os.path.join(HERE, "..", "drafts", x["md"])
    text = open(path, encoding="utf-8").read()
    k.TITLES[path] = text.split("\n", 1)[0][2:].strip()
    lines = [l.strip() for l in text.split("## 本文\n", 1)[1].split("\n")]
    for full, _ in x["body_images"]:
        assert lines.count(full) == 1, (full[:20], lines.count(full))
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [x["cat"]]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": path, "slug": x["slug"], "seo_slug": x["seo_slug"],
        "cta_url": f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={x['utm']}",
        "excerpt": x["excerpt"], "focus_keyword": x["focus_keyword"],
        "category_ids": [x["cat"]], "tag_ids": nr.tag_ids(x["tags"]), "related": related,
        "eyecatch_prompt": x["eyecatch_prompt"], "eyecatch_main_html": x["eyecatch_main_html"],
        "eyecatch_subtitle": x["eyecatch_subtitle"], "eyecatch_main_size": x["eyecatch_main_size"],
        "body_images": x["body_images"],
    }


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[1] == "--verify":
        base.verify(sys.argv[3], make_cfg(sys.argv[2])["cta_url"]); sys.exit()
    cfg = make_cfg(sys.argv[1])
    print("excerpt len:", len(cfg["excerpt"]))
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": cfg["seo_slug"]}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
