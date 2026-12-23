"""Start with spoken words. Codex edits the shot choices in plan.json."""

import json, re, math, shutil, tempfile
from pathlib import Path
from .project import ROOT, slug, put, read, require, compile_project


def phrases(text):
    """Propose readable speech units without rewriting the narration."""
    result = []
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text.strip()):
        tokens = sentence.split()
        while tokens:
            k = min(8, len(tokens))
            while k > 1 and len(" ".join(tokens[:k])) > 42:
                k -= 1
            if len(tokens) > k:
                cut = next(
                    (i for i in range(k, 2, -1) if tokens[i - 1].endswith((",", ":", "—"))), None
                )
                if cut:
                    k = cut
                elif len(tokens) - k < 3:
                    k = max(1, len(tokens) // 2)
            result.append(tokens[:k])
            tokens = tokens[k:]
    return result


def layout(words):
    if len(" ".join(words)) <= 23 or len(words) < 2:
        return " ".join(words)
    k = min(
        range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:])))
    )
    return " ".join(words[:k]) + "|" + " ".join(words[k:])


def draft(text, number):
    require(
        text.strip() and "|" not in text,
        "Provide clean spoken text. Use words for the vertical bar.",
    )
    beats = []
    t = 0
    for words in phrases(text):
        width = max(1.25, len(words) / 2.35 + 0.23)
        focus = max(range(len(words)), key=lambda i: len(words[i].strip(".,!?")))
        beats.append(
            dict(
                at=round(t, 2),
                say=layout(words),
                focus=focus,
                on=round(t + width * focus / len(words) * 0.87, 2),
                shot=None,
            )
        )
        t += width
    return dict(
        number=number,
        title="",
        hook="",
        alt="",
        goal="",
        seconds=max(5, math.ceil(t + 0.6)),
        end="",
        cover=0,
        chapter="",
        post="",
        evidence="",
        beats=beats,
    )


def start(key, path):
    key = slug(key)
    p = ROOT / "episodes" / key
    require(not p.exists() and not (ROOT / "examples" / key).exists(), "Choose an unused ID.")
    text = read(path).strip()
    first = re.match(r"\d+", key)
    plan = draft(text, int(first[0]) if first else 8)
    p.mkdir(parents=True)
    shutil.copyfile(path, p / "Original.txt")
    put(p / "Script.txt", text)
    put(p / "plan.json", plan)
    print(
        p / "plan.json",
        "— editorial draft. Codex should now assign the shots and complete the plan.",
    )


def arrange(p):
    require(p.parent.name == "episodes", "Arrange in your own episode directory.")
    plan = json.loads(read(p / "plan.json"))
    data = {
        name: plan[name]
        for name in ["number", "title", "hook", "alt", "goal", "seconds", "end", "cover", "chapter"]
    }
    data.update(
        brand="ExcelFDE",
        roadmap=plan.get("roadmap", False),
        originalPace=False,
        scenes=[],
        sounds=[],
        captions=[],
    )
    require(plan["post"].strip() and plan["evidence"].strip(), "Add the posting copy and evidence.")
    board = [
        "# " + data["title"],
        "",
        data["goal"],
        "",
        plan["evidence"],
        "",
        "Seconds | Exact narration | What changes | Emphasis | Sound",
        "---|---|---|---|---",
    ]
    for i, beat in enumerate(plan["beats"]):
        at = beat["at"]
        say = beat["say"]
        focus = beat["focus"]
        shot = beat.get("shot")
        if shot:
            data["scenes"].append([at, *shot])
        elif not i:
            raise ValueError("Assign the opening shot. See docs/new-script.md.")
        cue = [at, say, focus, beat["on"]]
        if "until" in beat:
            cue.append(beat["until"])
        data["captions"].append(cue)
        sound = beat.get("sound")
        if sound:
            data["sounds"].append(sound)
        action = beat.get("action") or (" · ".join(shot) if shot else "Hold the current shot")
        speech = say.replace("|", " ")
        require(
            type(focus) is int and 0 <= focus < len(speech.split()), f"Check focus on beat {i+1}"
        )
        board.append(
            " | ".join(
                str(x).replace("|", " / ")
                for x in [at, speech, action, speech.split()[focus], sound or "—"]
            )
        )
    # Validate in isolation before changing any generated source.
    with tempfile.TemporaryDirectory() as tmp:
        temp = Path(tmp) / "episodes" / "plan"
        temp.mkdir(parents=True)
        put(temp / "reel.json", data)
        shutil.copyfile(p / "Script.txt", temp / "Script.txt")
        compile_project(temp)
    put(p / "reel.json", data)
    put(p / "Storyboard.md", "\n".join(board))
    put(p / "Sources.md", plan["evidence"])
    put(p / "Post caption.txt", plan["post"])
    print("Ready to preview", p)
