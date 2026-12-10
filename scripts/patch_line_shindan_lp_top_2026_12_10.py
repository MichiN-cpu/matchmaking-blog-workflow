"""
LINE診断LP（/post/line-shindan）の最初の画面を直す。2026-12-10、野田さんの助言＋みっちゃんOK。
- タイトルを一言「相談の前に、まず無料のLINE診断」に
- 本文の一番上にボタン「無料のLINE診断をはじめる」（計測リンク Ok4zdLo のまま）
- ごあいさつ・説明はボタンの下へ
変更前のバックアップ: drafts/line_shindan_lp_2026-11/backup_before_2026-12-10.json
使い方: python3 patch_line_shindan_lp_top_2026_12_10.py
"""
import os, sys, json, copy, requests
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import post_karikousai_line_2026_11 as k
c = k.c
H = c.wix_headers()
PID = "61f11957-8274-4e1f-b6a4-f2742c1549b7"
NEW_TITLE = "相談の前に、まず無料のLINE診断"
BK = os.path.join(HERE, "..", "drafts", "line_shindan_lp_2026-11", "backup_before_2026-12-10.json")

d = json.load(open(BK, encoding="utf-8"))
old = d["richContent"]["nodes"]
assert old[7]["id"] == "topbtnlead" and old[8]["type"] == "BUTTON"


def para(text, center=True, nid=""):
    n = {"type": "PARAGRAPH", "id": nid, "nodes": [], "paragraphData": {}}
    if text:
        n["nodes"] = [{"type": "TEXT", "id": "", "nodes": [], "textData": {"text": text, "decorations": []}}]
    if center:
        n["paragraphData"] = {"textStyle": {"textAlignment": "CENTER"}}
    return n


btn = copy.deepcopy(old[8])
btn["buttonData"]["text"] = "無料のLINE診断をはじめる"
top = [
    btn,
    para("6つの質問・約2分。結果と処方箋はLINEで届きます。", nid="toplead2"),
    para("", center=False, nid="topsp1"),
    copy.deepcopy(old[10]) | {"id": "topdiv1"},
    para("", center=False, nid="topsp2"),
]
# ごあいさつ（0〜5）→ 旧「今すぐ診断」行と旧ボタン（6〜8）は外す → 9以降はそのまま
new_nodes = top + old[0:6] + old[9:]
rc = copy.deepcopy(d["richContent"])
rc["nodes"] = new_nodes

r = requests.patch(f"{c.WIX_BASE}/blog/v3/draft-posts/{PID}", headers=H, timeout=60,
                   json={"draftPost": {"id": PID, "title": NEW_TITLE, "richContent": rc},
                         "fieldMask": {"paths": ["title", "richContent"]}})
print("patch", r.status_code, r.text[:300] if r.status_code != 200 else "")
r.raise_for_status()
p = requests.post(f"{c.WIX_BASE}/blog/v3/draft-posts/{PID}/publish", headers=H, timeout=60)
print("publish", p.status_code, p.text[:300] if p.status_code != 200 else "")
p.raise_for_status()

chk = requests.get(f"{c.WIX_BASE}/blog/v3/posts/{PID}?fieldsets=RICH_CONTENT", headers=H, timeout=30).json()["post"]
print("title:", chk["title"])
for i, n in enumerate(chk["richContent"]["nodes"][:10]):
    t = n.get("buttonData", {}).get("text") or "".join(x.get("textData", {}).get("text", "") for x in n.get("nodes", []))
    print(i, n["type"], t[:50])
