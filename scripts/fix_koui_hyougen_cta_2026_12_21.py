"""koui-hyougen下書きの末尾（研究注記・実写写真・CTA）を補って本文を差し替える。画像3枚は既存ノードを再利用。"""
import os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post_koui_hyougen_2026_12_21 as P
k, base, c = P.k, P.base, P.c
DID = "465b5f62-8f99-4a90-8ab7-5550a39e33b7"
cur = requests.get(f"{c.WIX_BASE}/blog/v3/draft-posts/{DID}?fieldsets=RICH_CONTENT", headers=c.wix_headers(), timeout=30).json()["draftPost"]
old_imgs = [n for n in cur["richContent"]["nodes"] if n["type"] == "IMAGE"]
assert len(old_imgs) == 3
title, blocks = base.load_draft(P.MD)
anchors = [P.line("小さく見つけたものを、小さく言葉にする。"), P.line("だから私は、愛の表現の練習は"), P.line("一度にたくさんじゃなくていい。")]
dummy = {"url": "https://static.wixstatic.com/media/x.png", "id": "x", "width": 1, "height": 1}
nodes = base.build_nodes(blocks, P.CTA, {a: dummy for a in anchors})
it = iter(old_imgs)
nodes = [next(it) if (n["type"] == "IMAGE" and "x.png" in str(n)) else n for n in nodes]
r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{DID}", headers=c.wix_headers(),
                   json={"draftPost": {"richContent": {"nodes": nodes, "metadata": {"version": 1}}}, "fieldMask": "richContent"}, timeout=30)
print("patch:", r.status_code, r.text[:200] if not r.ok else "")
base.verify(DID, P.CTA)
