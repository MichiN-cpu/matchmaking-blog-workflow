"""
【男女共通】統計もの2本（2026-12-10作成・日付枠未定）。Wixには下書き保存のみ（publish:false）。
  hitogara : 結婚相手に求める条件（人柄）
  8wari    : 34歳までに約8割（初婚）
ベース: post_onegai_jouzu_josei_2026_12_23.py
使い方: python3 post_kekkon_data_2026_12_10.py hitogara|8wari     検証のみ: --verify <hitogara|8wari> <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "kekkon_data_2026-12")
os.makedirs(base.D, exist_ok=True)

CAT_OMIAI = "5089ac63-e2ce-4de1-b472-3512a77401af"   # お見合い（仮決定）
CAT_30DAI = "ce3b3deb-a05e-4093-a1a3-aa657693da8d"   # 30代婚活（男女・悩み別）（仮決定）

NOPOCKET = "natural realistic body proportions, head proportionate to body, hands not in pockets"
M30 = "a kind-looking Japanese man in his 30s, " + NOPOCKET
W30 = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
WL = "a beautiful Japanese woman in her late 30s, East Asian appearance, black hair"
ML = "a kind-looking Japanese man in his late 30s, " + NOPOCKET
M40 = "a kind-looking Japanese man in his early 40s, " + NOPOCKET
W40 = "a beautiful Japanese woman in her early 40s, East Asian appearance, black hair"

CFGS = {
 "hitogara": {
    "md": "draft_2026-12-10_kekkon-aite-hitogara.md", "cat": CAT_OMIAI,
    "slug": "2026-12-10_kekkon_aite_hitogara", "seo_slug": "kekkon-aite-hitogara",
    "utm": "2026-12-10-kekkon-aite-hitogara",
    "excerpt": ("結婚相手に求める条件、全国の独身男女が「重視する」と答えた1位は、容姿でも年収でも家事でもありませんでした。"
                "国の調査（出生動向基本調査2021年）の数字と、2つの研究をもとに、「人柄」の中身と、お見合いで穏やかさを確かめる3つの場面を、"
                "公認心理師の仲人が愛媛・松山で婚活中の方へお話しします。"),
    "focus_keyword": "結婚相手 条件 人柄",
    "tags": ["婚活", "結婚相手の条件", "相手の見極め方", "お見合い", "パートナーシップ", "心構え", "心理学", "素直婚", "家事分担", "愛媛 婚活"],
    "eyecatch_prompt": (M30 + " and " + W30 + " sitting across from each other at a bright cafe table by a window, both relaxed with shoulders down, "
                        "laughing gently together, coffee cups on the table, soft bokeh background, wide shot"),
    "eyecatch_main_html": '容姿でも、年収でも、<br><span class="accent">家事の腕でもなかった。</span>',
    "eyecatch_subtitle": "――独身男女が結婚相手に「いちばん重視する」と答えた条件",
    "eyecatch_main_size": 58,
    "body_images": [
        ("つまり、あなたの婚活では、「この人といると、穏やかでいられる」は、ただの気分ではなく、からだが安心している合図なのかもしれません。",
         W30 + " and " + M30 + " relaxed at a bright cafe, she is smiling with a deep easy breath, he is listening kindly, seen from the side"),
        ("ひとつめは、予定どおりにいかなかったとき。",
         W30 + " and " + M30 + " sharing one umbrella on a city street on a rainy day, laughing together at the unexpected change of plans, bright clean daylight"),
        ("仕事で疲れて帰った夜、玄関のドアを開けると、「おかえり」の声のトーンだけで、肩がすっと下がる。",
         W30 + " coming home after work and being greeted warmly by " + M30 + " at the bright entrance of a cozy home, both smiling gently"),
    ],
 },
 "8wari": {
    "md": "draft_2026-12-10_kekkon-34sai-8wari.md", "cat": CAT_30DAI,
    "slug": "2026-12-10_kekkon_34sai_8wari", "seo_slug": "kekkon-34sai-8wari",
    "utm": "2026-12-10-kekkon-34sai-8wari",
    "excerpt": ("「結婚する人の8〜9割は34歳まで」。人口動態統計で計算し直すと、2024年は男性78%・女性84%が約8割。ただし「結婚した人のうち」の割合です。"
                "35歳以降に初めて結婚した人も毎年、男性約5万6千人・女性約4万1千人。焦らず、今日を動き出しの合図にする考え方を、愛媛・松山の仲人がお伝えします。"),
    "focus_keyword": "初婚 34歳まで 割合",
    "tags": ["婚活", "晩婚化", "初婚年齢", "30代 婚活", "40代 婚活", "心構え", "心理学", "素直婚", "愛媛 婚活"],
    "eyecatch_prompt": (WL + " smiling warmly and looking up with hopeful bright eyes at a sunny winter park, wearing a soft light coat, "
                        + ML + " standing beside her smiling, bright clean daylight, wide shot"),
    "eyecatch_main_html": '「約8割が34歳まで」に<br><span class="accent">ドキッとしたあなたへ。</span>',
    "eyecatch_subtitle": "――同じ統計を最後まで読むと見えてくる、もうひとつの数字",
    "eyecatch_main_size": 56,
    "body_images": [
        ("不安は性格ではなく、反応パターンです。",
         WL + " sitting at a bright cafe window seat with a notebook, thoughtful face turning into a gentle hopeful smile, natural daylight"),
        ("35歳を過ぎてから、40歳を過ぎてから、ご縁がつながった方は、「ごく一部の特別な人」ではなく、毎年、何万人もいらっしゃるということなんですね。",
         W40 + " and " + M40 + " walking together in a sunny park in winter, smiling and chatting happily, seen from the side"),
        ("仕事帰りに、ふと立ち寄ったカフェで、お見合いの感想を、笑いながら思い返している。",
         WL + " and " + ML + " sitting side by side at a bright cafe looking at a smartphone together and laughing, natural daylight"),
    ],
 },
}


def make_cfg(name):
    x = CFGS[name]
    path = os.path.join(HERE, "..", "drafts", x["md"])
    text = open(path, encoding="utf-8").read()
    title = text.split("\n", 1)[0][2:].strip()
    k.TITLES[path] = title
    body = text.split("## 本文\n", 1)[1]
    lines = [l.strip() for l in body.split("\n")]
    resolved = []
    for full, prompt in x["body_images"]:
        assert lines.count(full) == 1, (full[:20], lines.count(full))
        resolved.append((full, prompt))
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [x["cat"]]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": path, "slug": x["slug"], "seo_slug": x["seo_slug"],
        "cta_url": f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={x['utm']}",
        "excerpt": x["excerpt"], "focus_keyword": x["focus_keyword"],
        "category_ids": [x["cat"]], "tag_ids": nr.tag_ids(x["tags"]), "related": related,
        "eyecatch_prompt": x["eyecatch_prompt"], "eyecatch_main_html": x["eyecatch_main_html"],
        "eyecatch_subtitle": x["eyecatch_subtitle"], "eyecatch_main_size": x["eyecatch_main_size"],
        "body_images": resolved,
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
