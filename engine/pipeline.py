import os, subprocess as sp, sys, shutil, json, argparse, hashlib
from pathlib import Path
from .project import ROOT, slug, source, destination, require, compile_project, put, read
from .audio import mix
from .verify import verify, grid, board


def command(*args):
    sp.run(args, check=True)


def configure():
    import imageio_ffmpeg

    ff = os.environ.get("REEL_FFMPEG") or imageio_ffmpeg.get_ffmpeg_exe()
    probe = (
        os.environ.get("REEL_FFPROBE")
        or sp.check_output(
            ["node", "-p", "require('@ffprobe-installer/ffprobe').path"], text=True
        ).strip()
    )
    os.environ.update(STUDIO_FFMPEG=ff, STUDIO_FFPROBE=probe)
    return ff, probe


def doctor(tools):
    print("Python", sys.version.split()[0])
    for binary in ("node", *tools):
        print(
            sp.check_output(
                [binary, "-version" if binary != "node" else "--version"], text=True
            ).splitlines()[0]
        )
    command("node", "engine/browser.cjs")
    command(sys.executable, "tests/teaching_cases.py")
    for p in sorted((ROOT / "examples").iterdir()):
        d, srt = compile_project(p)
        ref = json.loads(read(p / "reference.json"))
        mp4 = ROOT / "reference" / ref["file"]
        require(hashlib.sha256(mp4.read_bytes()).hexdigest() == ref["sha256"], f"{mp4} damaged")
        require(
            srt.strip()
            == read(ROOT / "reference" / "Posting files" / p.name / "Subtitles.srt").strip(),
            "Reference captions changed",
        )
        print(p.name, d["title"], "OK")


def new(key):
    key = slug(key)
    require(not (ROOT / "examples" / key).exists(), "Pick a fresh ID outside examples")
    p = ROOT / "episodes" / key
    require(not p.exists(), "Episode already exists. Choose a new ID.")
    shutil.copytree(ROOT / "templates" / "starter", p)
    d = json.loads(read(p / "reel.json"))
    if key.isdigit() and 1 <= int(key) <= 9999:
        d["number"] = int(key)
    put(p / "reel.json", d)
    print("Edit", p)


def readout(p, out, d):
    paragraphs = read(p / "Script.txt").strip().split("\n\n")
    put(
        out / "read.json",
        dict(
            episode=p.name,
            title=d["title"],
            openings=[paragraphs[0], d["alt"]],
            body=paragraphs[1:],
            guide=[
                "ExcelFDE · Excel eff dee ee",
                "FDE · eff dee ee",
                "API · ay pee eye",
                "SQL · ess cue ell",
                "Smile on the opening question. Leave a beat before the answer.",
            ],
        ),
    )
    command("node", "engine/reading.cjs", out)


def work(mode, key):
    p = source(key)
    out = destination(p)
    out.mkdir(parents=True, exist_ok=True)
    if mode == "read":
        readout(p, out, json.loads(read(p / "reel.json")))
        return out
    d, srt = compile_project(p)
    if mode == "check":
        print(key, len(d["scenes"]), "scenes,", len(d["cues"]), "captions")
        return p
    if mode == "verify":
        verify(out, d)
        return out
    if mode == "mix":
        mix(p, out, d)
        return out
    if mode == "build" and not (out / "Frames.jpg").exists():
        raise ValueError(f"Preview this exact version first with studio.py preview {key}")
    put(out / "episode.json", d)
    put(out / "Subtitles.srt", srt)
    shutil.copyfile(p / "Post caption.txt", out / "Post caption.txt")
    if (p / "roadmap.png").exists():
        shutil.copyfile(p / "roadmap.png", out / "roadmap.png")
    readout(p, out, d)
    if mode == "build":
        mix(p, out, d)
    command("node", "engine/render.cjs", mode, out)
    grid(out)
    if mode == "preview":
        board(out, d)
    if mode == "build":
        verify(out, d)
    return out


def main():
    parser = argparse.ArgumentParser(description="ExcelFDE film studio. Run setup once before use.")
    parser.add_argument(
        "action",
        choices=[
            "script",
            "arrange",
            "doctor",
            "new",
            "check",
            "read",
            "preview",
            "mix",
            "build",
            "verify",
            "cover",
            "share",
            "test",
            "words",
        ],
    )
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args()
    mode = args.action
    keys = args.ids
    tools = configure()
    if mode == "script":
        from .script import start

        require(len(keys) == 2, "Use script ID script.txt")
        return start(*keys)
    if mode == "arrange":
        from .script import arrange

        require(len(keys) == 1, "Use arrange ID")
        return arrange(source(keys[0]))
    if mode == "doctor":
        return doctor(tools)
    if mode == "test":
        doctor(tools)
        command(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v")
        return
    if mode == "share":
        from .share import share

        require(len(keys) > 1, "Use share NAME ID [ID ...]")
        return share(slug(keys[0]), keys[1:])
    require(keys, "Supply an episode ID, e.g. 05")
    for key in keys:
        if mode == "new":
            new(key)
        elif mode == "words":
            from .words import words

            p = source(key)
            words(destination(p))
        else:
            print(work(mode, key), flush=True)
