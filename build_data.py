#!/usr/bin/env python3
"""Build data.js for the Chinese site (4 buckets, HSK/format/length tags)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
src = json.loads((ROOT / "ci_top400.json").read_text())
playlists = json.loads((ROOT / "playlists.json").read_text())


def dur_seconds(iso):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    h, mn, s = (int(x) if x else 0 for x in m.groups())
    return h * 3600 + mn * 60 + s


def fmt_dur(s):
    h, r = divmod(s, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def length_bucket(s):
    if s < 5 * 60:
        return "short"
    if s < 15 * 60:
        return "medium"
    if s < 30 * 60:
        return "long"
    return "very-long"


HSK_RX = [
    (re.compile(r"\bHSK\s*6\b", re.I), "HSK6"),
    (re.compile(r"\bHSK\s*5\b", re.I), "HSK5"),
    (re.compile(r"\bHSK\s*4\b", re.I), "HSK4"),
    (re.compile(r"\bHSK\s*3\b", re.I), "HSK3"),
    (re.compile(r"\bHSK\s*2\b", re.I), "HSK2"),
    (re.compile(r"\bHSK\s*1\b", re.I), "HSK1"),
]

FORMAT_RULES = [
    (re.compile(r"podcast|播客", re.I), "podcast"),
    (re.compile(r"\bvlog\b|vlog|旅行|旅游", re.I), "vlog"),
    (re.compile(r"interview|采访|访谈", re.I), "interview"),
    (re.compile(r"conversation|对话|聊天|chat|talking", re.I), "conversation"),
    (re.compile(r"story|故事|童话|寓言", re.I), "story-reading"),
    (re.compile(r"grammar|语法", re.I), "grammar-lesson"),
    (re.compile(r"vocab|word|词汇|词语", re.I), "vocab-lesson"),
    (re.compile(r"culture|food|recipe|料理|文化|美食", re.I), "culture"),
    (re.compile(r"news|新闻|时事", re.I), "news"),
    (re.compile(r"history|历史", re.I), "history"),
    (re.compile(r"film|movie|电影|影评", re.I), "film-review"),
]


def hsk(title):
    for rx, lvl in HSK_RX:
        if rx.search(title):
            return lvl
    return None


def fmt(title):
    for rx, label in FORMAT_RULES:
        if rx.search(title):
            return label
    return "lesson"


def has_english(title):
    return bool(re.search(r"\beng(\.|lish)?( sub)?|\[?eng sub\]?", title, re.I))


slim = {}
for level in ["beginner", "intermediate", "advanced", "native"]:
    out = []
    for v in src[level]:
        secs = dur_seconds(v["duration"])
        title = v["title"]
        out.append({
            "id": v["id"],
            "title": title,
            "channel": v["channel_title"],
            "channel_id": v["channel_id"],
            "views": v["views"],
            "duration_s": secs,
            "duration": fmt_dur(secs),
            "published": v["published_at"][:10],
            "tags": {
                "hsk": hsk(title),
                "format": fmt(title),
                "length": length_bucket(secs),
                "english_subs": has_english(title),
            },
        })
    slim[level] = out

site_data = {
    "playlists": playlists,
    "videos": slim,
    "channels": sorted({v["channel"] for lst in slim.values() for v in lst}),
}

(ROOT / "site" / "data.js").write_text(
    "window.SITE_DATA = " + json.dumps(site_data, ensure_ascii=False) + ";\n"
)
print("Wrote chinese/site/data.js")
print({k: len(v) for k, v in slim.items()})
from collections import Counter
for level in ["beginner", "intermediate", "advanced", "native"]:
    print(f"\n{level}:")
    for tag in ["hsk", "format", "length"]:
        c = Counter(v["tags"][tag] for v in slim[level])
        print(f"  {tag}: {dict(c)}")
