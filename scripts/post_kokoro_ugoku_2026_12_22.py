"""
前編【男女共通】心が動いた瞬間（kokoro-ugoku-date）／後編【男女共通】松山デートのアイデア集（matsuyama-date-ideas）。
Wixには下書き保存のみ（publish:false）。ベース: post_koui_hyougen_2026_12_21.py
追加: 「### 」→H3小見出し、「▶ 名前 URL」→名前にLINKを付けた段落（URLは表示しない）
使い方: python3 post_kokoro_ugoku_2026_12_22.py zenpen|kouhen     検証のみ: --verify zenpen|kouhen <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "kokoro_ugoku_2026-12")
os.makedirs(base.D, exist_ok=True)
CAT = "3f5f378d-a4f4-47e0-90a7-ab4daa27504e"  # 仮交際

NOPOCKET = "natural realistic body proportions, head proportionate to body, hands not in pockets"
W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
M = "a kind-looking Japanese man in his 30s, " + NOPOCKET


def h3(text):
    return {"type": "HEADING", "id": c.nid(), "nodes": [
        {"type": "TEXT", "id": c.nid(), "nodes": [], "textData": {"text": text, "decorations": []}}
    ], "headingData": {"level": 3}}


def link_p(text, url):
    return {"type": "PARAGRAPH", "id": c.nid(), "nodes": [
        {"type": "TEXT", "id": c.nid(), "nodes": [], "textData": {"text": text, "decorations": [
            {"type": "LINK", "linkData": {"link": {"url": url, "target": "BLANK"}}}]}}
    ], "paragraphData": {}}


def build_nodes(blocks, cta_url, images):
    nodes = []
    for block in blocks:
        b = block.strip()
        if b == "---":
            continue
        if b.startswith("## "):
            nodes.extend(c.section_heading(b[3:].strip()))
            continue
        if b.startswith("### "):
            nodes.extend([c.sp(), h3(b[4:].strip())])
            continue
        if nodes:
            nodes.append(c.sp())
        lines = [l.strip() for l in b.split("\n") if l.strip()]
        if b.startswith("（ここに本人の実写"):
            nodes.append(c.real_photo_node())
        elif b.startswith("⬇️"):
            nodes.extend(c.cta_nodes(cta_url))
        elif lines and all(l.startswith("・") for l in lines):
            nodes.append(k.bullet_list([l[1:].strip() for l in lines]))
        else:
            for line in lines:
                if line.startswith("▶") and " http" in line:
                    label, url = line.rsplit(" ", 1)
                    nodes.append(link_p(label, url))
                else:
                    nodes.append(c.p(line))
                if line in images:
                    nodes.extend([c.sp(), c.image_node(images[line]), c.sp()])
    return nodes


base.build_nodes = build_nodes

CFGS = {
 "zenpen": {
    "md": "draft_2026-12-19_kokoro-ugoku-date.md", "slug": "2026-12-22_kokoro_ugoku_date", "seo_slug": "kokoro-ugoku-date",
    "utm": "2026-12-22-kokoro-ugoku-date",
    "excerpt": ("仮交際でお食事デートを重ねても、なんだか距離が縮まらない。そんな方へ。2人の距離は「心が動いた瞬間」に近づきます。"
                "大山祇神社のお祭りや浴衣デートで気づいたことと、新しい体験を一緒にする研究をもとに、愛媛・松山の仲人が交際の深め方をお話しします。"),
    "focus_keyword": "仮交際 デート 深め方",
    "tags": ["婚活", "仮交際", "デート", "交際の深め方", "コミュニケーション", "心理学", "自己拡張", "夫婦関係", "素直婚", "愛媛 婚活"],
    "eyecatch_prompt": (W + " and " + M + " walking side by side at a lively Japanese shrine festival in daytime, both laughing with surprise at something, "
                        "natural daylight, vivid crisp colors, wide shot"),
    "eyecatch_main_html": '食事デートを重ねても、<br><span class="accent">距離が縮まらないのは？</span>',
    "eyecatch_subtitle": "――2人の距離は「心が動いた瞬間」に近づきます",
    "eyecatch_main_size": 54,
    "body_images": [
        ("それを見ていると、気が合うかどうか",
         W + " and " + M + " sitting side by side on a bench looking at the same view and laughing together, bright park, natural daylight"),
        ("同じペースで歩けたんです。",
         "a Japanese couple in their 50s in casual clothes walking side by side up old stone steps toward a Japanese shrine on a sunny day, smiling, seen from a little behind, " + NOPOCKET),
        ("その日から、もう少し力を抜いて",
         "a Japanese couple in their 50s wearing summer yukata, the man holding a folding fan, laughing together on a summer evening shopping street with lanterns, crisp clean colors, " + NOPOCKET),
    ],
 },
 "kouhen": {
    "md": "draft_2026-12-21_matsuyama-date-ideas.md", "slug": "2026-12-22_matsuyama_date_ideas", "seo_slug": "matsuyama-date-ideas",
    "utm": "2026-12-22-matsuyama-date-ideas",
    "excerpt": ("「次のデート、どこに行こう？」と迷ったら。浴衣で土曜夜市、カウンターのおまかせの握り、みかんジュースの飲み比べ、デート服選び、蛍まつりの計画まで。"
                "松山の具体的なお店やイベントと一緒に、2人の心が動くデートのアイデアを、愛媛・松山の仲人がご紹介します。"),
    "focus_keyword": "松山 デート 婚活",
    "tags": ["婚活", "仮交際", "デート", "松山 デート", "交際の深め方", "コミュニケーション", "心理学", "素直婚", "愛媛 婚活"],
    "eyecatch_prompt": (W + " and " + M + " in summer yukata walking together and smiling at a lively Japanese summer night market street with paper lanterns, "
                        "she holds a snack, crisp clean colors, wide shot"),
    "eyecatch_main_html": '「次のデート、<br><span class="accent">どこに行こう？」</span>',
    "eyecatch_subtitle": "――松山で、2人の心が動くデートのアイデア集",
    "eyecatch_main_size": 60,
    "body_images": [
        ("2種類選んで、交換しながら飲み比べ。",
         W + " and " + M + " at a bright modern juice shop counter, each holding a small glass of fresh orange mandarin juice, comparing tastes and laughing, natural daylight"),
        ("試着室から出てきた彼の照れた顔",
         M + " stepping out of a fitting room in a bright clothing store wearing a new stylish shirt with a shy smile, " + W + " looking at him and laughing happily"),
        ("「じゃあ、このあとどうする？」と",
         W + " and " + M + " sitting in a parked car on a rainy evening, looking at a smartphone together and smiling while making a new plan, soft interior light, crisp colors"),
    ],
 },
}


def make_cfg(name):
    x = CFGS[name]
    md = os.path.join(HERE, "..", "drafts", x["md"])
    k.TITLES[md] = open(md, encoding="utf-8").readline()[2:].strip()
    lines = [l.strip() for l in open(md, encoding="utf-8").read().split("## 本文\n", 1)[1].split("\n")]
    imgs = []
    for prefix, prompt in x["body_images"]:
        hit = [l for l in lines if l.startswith(prefix)]
        assert len(hit) == 1, (prefix, len(hit))
        imgs.append((hit[0], prompt))
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": md, "slug": x["slug"], "seo_slug": x["seo_slug"],
        "cta_url": f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={x['utm']}",
        "excerpt": x["excerpt"], "focus_keyword": x["focus_keyword"], "category_ids": [CAT],
        "tag_ids": nr.tag_ids(x["tags"]), "related": related,
        "eyecatch_prompt": x["eyecatch_prompt"], "eyecatch_main_html": x["eyecatch_main_html"],
        "eyecatch_subtitle": x["eyecatch_subtitle"], "eyecatch_main_size": x["eyecatch_main_size"],
        "body_images": imgs,
    }


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[1] == "--verify":
        x = CFGS[sys.argv[2]]
        base.verify(sys.argv[3], f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={x['utm']}")
        sys.exit()
    cfg = make_cfg(sys.argv[1])
    print("excerpt len:", len(cfg["excerpt"]))
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": cfg["seo_slug"]}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
