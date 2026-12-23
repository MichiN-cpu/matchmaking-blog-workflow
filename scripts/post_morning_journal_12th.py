"""
モーニングジャーナル第12期 お誘いブログ（あすなる愛媛版／NLP island版）
2026-12-23作成。Wixには下書き保存のみ（publish:false）

使い方:
  python3 post_morning_journal_12th.py asunaru     # 画像3枚を新しく生成
  python3 post_morning_journal_12th.py nlpisland   # asunaruで作った画像を再利用（生成しない）
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import post_keikaku_josei_dansei_2026_09_common as common
import post_morning_journal_11th as m11

DRAFTS = os.path.join(os.path.dirname(__file__), "..", "drafts")
IMG_SLUG = "2026-12-23_morning-journal-12th"

m11.CFGS["asunaru"].update({
    "draft_path": os.path.join(DRAFTS, "draft_2026-12-23_morning-journal-12th_asunaru.md"),
    "slug": IMG_SLUG,
    "title": "完璧じゃなくていい朝が、婚活を軽くする。――モーニングジャーナル第12期、1月13日スタート",
    "excerpt": "前の晩のモヤモヤを、朝まで持ち越していませんか？ 気がかりを書き出して、どうなりたいかを書き、その気持ちを味わって、今日やることを決める。たった15分の4つのステップが、婚活の心を軽くします。休んでもOK、50%できたら完了。モーニングジャーナル第12期は1月13日スタートです。",
    "focus_keyword": "婚活 考えすぎ ジャーナリング 朝活 松山",
    "cta_url": "https://www.asunaru.jp/soudan?utm_source=blog&utm_medium=cta&utm_campaign=2026-12-23-morning-journal-12",
    "insert_after": [
        ("婚活に当てはめると", "sec", "気がかり→どうなりたいか→気持ち→今日やること。"),
        ("これは婚活も同じです。", "hope", "50%できたら完了。軽やかな朝から。"),
    ],
})
m11.CFGS["nlpisland"].update({
    "draft_path": os.path.join(DRAFTS, "draft_2026-12-23_morning-journal-12th_nlpisland.md"),
    "slug": IMG_SLUG,
    "title": "50%できたら、もう完了。――朝15分のモーニングジャーナル、第12期は1月13日スタート",
    "excerpt": "「100日続けなきゃ」と思うと、始める前からしんどくなりますよね。でも、目指すのは完璧ではなく、1日の1%を自分の心のために使う習慣。気がかりから今日の行動までを4つに分けて書く、今のお気に入りの書き方もご紹介します。第12期は1月13日スタート。",
    "focus_keyword": "モーニングジャーナル 朝活 ジャーナリング 習慣化 書き方",
    "insert_after": [
        ("問題から望む状態へ", "sec", "気がかり→どうなりたいか→気持ち→今日やること。"),
        ("50%できたら、完了。", "hope", "50%できたら完了。軽やかな朝から。"),
    ],
})
m11.COMMON_IMAGES.update({
    "eyecatch_prompt": (m11.BASE_STYLE + ", winter early morning, a Japanese woman in her 40s in a soft knit sweater "
        "writing happily in an open notebook at a white desk by a large window, pale blue dawn sky turning bright, "
        "a mug of hot tea beside the notebook, relaxed gentle smile, wide shot, plenty of empty space in the lower left"),
    "section_prompt": ("Photorealistic still life photograph, NO people, no hands, winter morning, an open blank notebook "
        "with a pen on a white desk, the pages lightly divided into four sections by faint pencil lines, no writing, no letters, "
        "a steaming mug of tea, bright clean dawn light from a window, crisp neutral colors, no text, no warm yellowish tint"),
    "hope_prompt": (m11.BASE_STYLE + ", a Japanese woman in her 30s stretching her arms happily by a bright window "
        "on a fresh winter morning, closed notebook on the table, relaxed and light-hearted expression, looking outside, not at camera"),
    "eyecatch_main_html": '完璧じゃなくていい。<br><span class="accent">朝の15分</span>で、心を軽く。',
    "eyecatch_subtitle": "――モーニングジャーナル第12期 1月13日スタート",
    "eyecatch_main_size": 46,
})

# 2026-12-02以降、gpt-image-1系はAPIで使えないため gpt-image-2 に切り替え
_orig_generate = common.client.images.generate
def _gen2(**kw):
    kw["model"] = "gpt-image-2"
    return _orig_generate(**kw)
common.client.images.generate = _gen2

if __name__ == "__main__":
    which = sys.argv[1]
    if len(sys.argv) > 2:  # 既にある下書きに画像だけ入れ直す
        cfg = dict(m11.CFGS[which], **m11.COMMON_IMAGES)
        common.WIX_SITE_ID = cfg["site_id"]
        common.add_images(sys.argv[2], cfg)
        sys.exit()
    if which == "nlpisland":
        orig = common.generate_image
        def reuse(prompt, filename):
            path = os.path.join(common.IMAGES_DIR, filename)
            return path if os.path.exists(path) else orig(prompt, filename)
        common.generate_image = reuse
    m11.run(which)
