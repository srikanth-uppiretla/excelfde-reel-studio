"""Authoring data and exact 60 Hz cues. No network or browser access."""

import json, re, hashlib, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(p):
    return Path(p).read_text(encoding="utf-8-sig").replace("\r", "")


def put(p, t):
    Path(p).write_text(
        t if isinstance(t, str) else json.dumps(t, indent=2, ensure_ascii=False) + "\n",
        encoding="utf8",
    )


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def slug(s):
    require(
        re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,47}", s),
        "Use a short episode ID with letters, digits, '-' or '_'.",
    )
    return s


def source(key):
    slug(key)
    p = ROOT / "episodes" / key
    if not p.exists():
        p = ROOT / "examples" / key
    require(p.is_dir(), f"No project {key}. Use new {key} first.")
    return p


def destination(p):
    digest = hashlib.sha256()
    for folder in (ROOT / "engine", ROOT / "assets", p):
        for f in sorted(folder.iterdir()):
            if f.is_file() and f.suffix.lower() not in (".pyc", ".dat"):
                digest.update(f.name.encode())
                digest.update(hashlib.sha256(f.read_bytes()).digest())
    digest.update((ROOT / "package-lock.json").read_bytes())
    return ROOT / "build" / p.name / digest.hexdigest()[:12]


def fr(t):
    require(isinstance(t, (int, float)) and math.isfinite(t) and t >= 0, f"Invalid time {t}")
    return round(t * 60)


def stamp(f):
    m = round(f * 1000 / 60)
    return f"{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}"


# Positional arguments after [seconds, title, kind]. See docs/scene-catalog.md.
ARGS = {
    "calendar": 4,
    "compare": 5,
    "route": 5,
    "desk": 3,
    "duo": 1,
    "stock": 2,
    "parcel": 3,
    "code": 3,
    "flow": 3,
    "chat": 3,
    "docs": 3,
    "doc": 3,
    "tests": 3,
    "order": 3,
    "seats": 3,
    "tutorial": 1,
    "map": 1,
    "road": 1,
    "end": 1,
}


def compile_project(p):
    d = json.loads(read(p / "reel.json"))
    for name in ("title", "hook", "alt", "goal", "end", "brand", "chapter"):
        require(isinstance(d.get(name), str) and d[name].strip(), f"Missing {name}")
    require(type(d.get("number")) is int and 1 <= d["number"] <= 9999, "Invalid episode number")
    require(
        not re.search(r'[<>:"/\\|?*\x00-\x1f]', d["title"])
        and len(d["title"]) <= 85
        and d["title"].strip(" .") == d["title"],
        "Use a short filename-safe title without punctuation at the end.",
    )
    require(
        len(d["hook"].split("|")) == 2 and all(d["hook"].split("|")),
        "Cover needs two lines separated by |",
    )
    require(1 <= len(d["end"].split("|")) <= 3, "Closing headline needs one to three lines")
    N = fr(d["seconds"])
    require(
        180 <= N <= 10800 and abs(N - d["seconds"] * 60) < 0.001,
        "Use 3 to 180 seconds on the 60 fps clock",
    )
    scenes = d["scenes"]
    require(
        len(scenes) >= 2 and scenes[0][0] == 0 and scenes[-1][2] == "end",
        "Start at zero and finish with an end scene",
    )
    require(
        type(d["cover"]) is int and 0 <= d["cover"] < len(scenes) - 1,
        "Select a zero-based non-closing cover scene",
    )
    starts = []
    review = {0, N - 1}
    for i, (start, title, kind, *args) in enumerate(scenes):
        require(
            kind in ARGS
            and (
                len(args) == ARGS[kind] or (kind == "flow" and len(args) == 4 and args[-1] == "off")
            ),
            f"Scene {i}: check {kind} arguments",
        )
        require(
            all(isinstance(x, str) and x.strip() for x in [title, *args]) and title.count("|") <= 1,
            f"Scene {i}: check title and labels",
        )
        if kind in ("calendar", "route"):
            require(args[-1] in ("ok", "off"), "Choose ok or off")
        if kind == "tests":
            require(
                all(x.count("|") == 1 and all(x.split("|")) for x in args[1:]),
                "Test rows need input|result",
            )
        a = math.ceil(start * 60 - 1e-7)
        b = math.ceil(scenes[i + 1][0] * 60 - 1e-7) if i + 1 < len(scenes) else N
        require(0 <= a < b <= N and b - a >= 18, f"Scene {i} is too short or out of order")
        starts.append(start)
        review.update((a, (a + b) // 2, b - 1))
    captions = d.pop("captions")
    cues = []
    srt = []
    spoken = []
    last = 0
    for i, row in enumerate(captions):
        start, s, index, on, *stop = row
        a = fr(start)
        b = fr(stop[0]) if stop else (fr(captions[i + 1][0]) if i + 1 < len(captions) else N)
        lines = s.split("|")
        words = " ".join(lines).split()
        require(
            len(stop) <= 1 and last <= a < b <= N and a <= fr(on) < b,
            f"Caption {i+1}: out of order, overlap or emphasis beyond the cue",
        )
        require(
            len(lines) <= 2 and all(0 < len(x) <= 36 and x == " ".join(x.split()) for x in lines),
            f"Caption {i+1}: use one or two short lines and single spaces",
        )
        require(
            type(index) is int and 0 <= index < len(words),
            f"Caption {i+1}: invalid zero-based focus index",
        )
        cue = dict(
            start=a,
            end=b,
            lines=lines,
            words=[[x, fr(on) if j == index else a, j == index] for j, x in enumerate(words)],
        )
        cues.append(cue)
        review.update(((a + b) // 2, fr(on)))
        last = b
        spoken += words
        srt.append(
            str(i + 1) + "\n" + stamp(a) + " --> " + stamp(b) + "\n" + "\n".join(lines) + "\n"
        )
    script = read(p / "Script.txt").strip()
    require(
        spoken and script.split() == spoken,
        "Spoken script and caption text disagree. Check spelling and punctuation.",
    )
    if p.parent.name == "episodes":
        require(
            d["brand"] == "ExcelFDE"
            and not re.search(r"\bfde\s+academy\b", " ".join(spoken), re.I),
            "Keep the approved ExcelFDE closing in new episodes.",
        )
    for at, name, gain in d["sounds"]:
        require(
            name in ("tap", "connect", "confirm") and 0 <= fr(at) < N and -60 <= gain <= -12,
            "Invalid sound event",
        )
    d.update(
        times=starts + [d["seconds"]],
        review=sorted(review),
        cues=cues,
        fps=60,
        exportName=f"ExcelFDE Reel {d['number']:02} - {d['title']}",
    )
    return d, "\n".join(srt) + "\n"
