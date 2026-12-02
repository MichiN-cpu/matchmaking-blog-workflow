"""
既存のWix下書きに、mdの本文・タイトル・抜粋を反映し直す（画像は既存のものを再利用・再生成しない）。
使い方: python3 resync_draft_text.py <投稿スクリプトのモジュール名> <DRAFT_ID> [--cover]
  --cover : タイトル変更に合わせてアイキャッチの文字を焼き直す（背景写真はキャッシュを使う）
2026-12-02 作成
"""
import os, sys, importlib, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mod = importlib.import_module(sys.argv[1]); did = sys.argv[2]; cover = "--cover" in sys.argv
base, c, cfg = mod.base, mod.c, mod.cfg

r = requests.get(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}?fieldsets=RICH_CONTENT", headers=c.wix_headers(), timeout=30)
r.raise_for_status()
old = r.json()["draftPost"]["richContent"]["nodes"]
def is_real(n): return n["imageData"]["image"]["src"].get("url") == c.REAL_PHOTO_URL
imgs = [n for n in old if n["type"] == "IMAGE" and not is_real(n)]
assert len(imgs) == len(cfg["body_images"]), (len(imgs), len(cfg["body_images"]))

title, blocks = base.load_draft(cfg["draft_path"])
for after, _ in cfg["body_images"]:
    assert any(after in b.split("\n") for b in blocks), f"挿入位置なし: {after[:20]}"
it = iter(imgs)
orig = c.image_node
c.image_node = lambda fo, caption="": next(it)
nodes = base.build_nodes(blocks, cfg["cta_url"], {a: None for a, _ in cfg["body_images"]})
c.image_node = orig
assert next(it, None) is None, "画像が余っています"

body = {"draftPost": {"title": title, "excerpt": cfg["excerpt"],
        "richContent": {"nodes": nodes, "metadata": {"version": 1}}}, "fieldMask": "title,excerpt,richContent"}
rp = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(), json=body, timeout=30)
print("本文更新:", rp.status_code, "" if rp.ok else rp.text[:300]); rp.raise_for_status()
c.set_seo(did, {"title": title, "excerpt": cfg["excerpt"], "focus_keyword": cfg["focus_keyword"]})

if cover:
    slug = cfg["slug"]
    bg = os.path.join(base.D, f"{slug}_eyecatch.png"); assert os.path.exists(bg), bg
    out = os.path.join(base.D, f"{slug}_eyecatch_composed.png")
    base.compose_eyecatch(bg_path=bg, main_html=cfg["eyecatch_main_html"], subtitle_text=cfg["eyecatch_subtitle"],
                          out_path=out, main_size=cfg.get("eyecatch_main_size", 50))
    cov = c.upload_image_file(out, os.path.basename(out)); assert cov
    mp = {"draftPost": {"media": {"custom": True, "wixMedia": {"image": {"id": cov.get("id", ""), "url": cov["url"],
          "height": cov.get("height", 1024), "width": cov.get("width", 1536), "filename": os.path.basename(out)}},
          "displayed": True}}, "fieldMask": "media"}
    print("カバー:", requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{did}", headers=c.wix_headers(), json=mp, timeout=30).status_code)
base.verify(did, cfg["cta_url"])
