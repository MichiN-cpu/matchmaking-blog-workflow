"""
【男性向け】ハーバード成人発達研究×「頼れる一人」（日付枠未定・木曜枠想定）。Wixには下書き保存のみ（publish:false）。
ベース: post_keigo_hazusu_josei_2026_12_12.py
使い方: python3 post_harvard_80nen_dansei_2026_12_14.py     検証のみ: --verify <DRAFT_ID>
"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_karikousai_line_2026_11 as k
base, c, nr = k.base, k.c, k.nr

HERE = os.path.dirname(os.path.abspath(__file__))
base.D = os.path.join(HERE, "..", "drafts", "harvard_2026-12")
os.makedirs(base.D, exist_ok=True)

MD = os.path.join(HERE, "..", "drafts", "draft_2026-12-14_harvard-80nen-ichinin-dansei.md")
TITLE = open(MD, encoding="utf-8").readline()[2:].strip()
k.TITLES[MD] = TITLE
CAT = "641187e4-a409-4c2f-9639-ecc548f26f15"  # 無料相談の前に読む（仮決定）
UTM = "2026-12-14-harvard-80nen-ichinin"
CTA = f"https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign={UTM}"

# 「**今週の一歩**」を太字ノードに変換
_orig_build = k.build_nodes
def build_nodes(blocks, cta_url, images):
    nodes = _orig_build(blocks, cta_url, images)
    for n in nodes:
        if n.get("type") == "PARAGRAPH" and n["nodes"] and n["nodes"][0].get("textData", {}).get("text") == "**今週の一歩**":
            n["nodes"][0]["textData"]["text"] = "今週の一歩"
            n["nodes"][0]["textData"]["decorations"] = [{"type": "BOLD", "fontWeightValue": 700}]
    return nodes
base.build_nodes = build_nodes

NOPOCKET = "natural realistic body proportions, head proportionate to body, hands not in pockets"
W = "a beautiful Japanese woman in her 30s, East Asian appearance, black hair"
M = "a kind-looking Japanese man in his 30s, " + NOPOCKET

lines = [l.strip() for l in open(MD, encoding="utf-8").read().split("## 本文\n", 1)[1].split("\n")]
def line(prefix):
    hit = [l for l in lines if l.startswith(prefix)]
    assert len(hit) == 1, (prefix, len(hit))
    return hit[0]

def make_cfg():
    related = [p["id"] for p in requests.post(f"{c.WIX_BASE}/blog/v3/posts/query", headers=c.wix_headers(),
               json={"query": {"filter": {"categoryIds": {"$hasSome": [CAT]}}, "paging": {"limit": 3}}}).json()["posts"]]
    return {
        "draft_path": MD, "slug": "2026-12-14_harvard_80nen_ichinin", "seo_slug": "harvard-80nen-ichinin", "cta_url": CTA,
        "excerpt": ("仕事から帰るとぐったりして、誰にも話さず一日が終わってしまう男性へ。80年以上続くハーバード大学の研究で、"
                    "50歳のコレステロール値より80歳の健康を言い当てたものは何だったのか。婚活を人生の「安全基地」探しとして捉え直す方法を、愛媛・松山の仲人がお話しします。"),
        "focus_keyword": "結婚 相手 選び方 男性 信頼できる人",
        "category_ids": [CAT],
        "tag_ids": nr.tag_ids(["婚活", "男性心理", "ハーバード大学", "人間関係", "心構え", "心理学", "孤独", "パートナーシップ", "素直婚", "愛媛 婚活"]),
        "related": related,
        "eyecatch_prompt": (M + " arriving home and sitting on a bright sofa, loosening his tie, a tired but gently smiling face, bright modern living room with window daylight, wide shot"),
        "eyecatch_main_html": '50歳のコレステロール値より、<br>80歳の元気を<br><span class="accent">言い当てたもの。</span>',
        "eyecatch_subtitle": "――仕事から帰って、ぐったり座り込む夜に",
        "eyecatch_main_size": 54,
        "body_images": [
            (line("パターンなら、少しずつ変えていけます。"),
             M + " sitting on a bright sofa at home, shoulders relaxing, thoughtful face turning into a gentle smile, natural daylight"),
            (line("「私が弱音を言っても"),
             W + " and " + M + " sitting across from each other at a bright cafe table, he is speaking honestly and she is listening with a warm smile, natural daylight"),
            (line("その日あったことを、ごはんを"),
             W + " and " + M + " eating dinner together at a bright home dining table, laughing and chatting comfortably, natural daylight"),
        ],
    }

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--verify":
        base.verify(sys.argv[2], CTA); sys.exit()
    cfg = make_cfg()
    print("excerpt len:", len(cfg["excerpt"]))
    did = base.run(cfg)
    r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(),
                       json={"draftPost": {"seoSlug": cfg["seo_slug"]}, "fieldMask": "seoSlug"}, timeout=30)
    print("seoSlug:", r.status_code)
    print("DRAFT_ID", did)
