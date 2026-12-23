"""Only the verified movie and three posting assets leave the build tree."""

import base64, json, shutil, zipfile, hashlib
from pathlib import Path
from .project import ROOT, read, put, source, destination, require


def share(name, keys):
    path = ROOT / "deliveries" / name
    archive = path.parent / (name + ".zip")
    require(not path.exists() and not archive.exists(), "Choose a fresh collection name")
    films = []
    files = {}
    seconds = 0
    for key in keys:
        d = destination(source(key))
        report = json.loads(read(d / "Checks.json"))
        data = json.loads(read(d / "episode.json"))
        mp4 = data["exportName"] + ".mp4"
        require(
            Path(mp4).name == mp4
            and hashlib.sha256((d / mp4).read_bytes()).hexdigest() == report["sha256"],
            "Movie changed after verification",
        )
        no = f"{data['number']:02}"
        require(no not in {f["number"] for f in films}, "Episode numbers must be unique")
        films.append(dict(number=no, file=mp4, title=data["title"], seconds=data["seconds"]))
        seconds += data["seconds"]
        files[Path(mp4)] = d / mp4
        for f in ["Subtitles.srt", "Post caption.txt", "thumbnail.png"]:
            files[Path("Posting files") / no / f] = d / f

    def encoded(n):
        return base64.b64encode((ROOT / "assets" / n).read_bytes()).decode("ascii")

    template = (
        read(ROOT / "engine/watch.html")
        .replace("{{LOGO}}", encoded("site.png"))
        .replace("{{FONT}}", encoded("NunitoSans.woff2"))
    )
    total = round(seconds)
    template = template.replace(
        "{{TOTAL}}",
        f"{len(films):02} {'FILM' if len(films)==1 else 'FILMS'} · {total//60:02}:{total%60:02}",
    )
    path.mkdir(parents=True)
    put(
        path / "Watch all.html",
        template.replace("{{DATA}}", json.dumps(films).replace("<", r"\u003c")),
    )
    for rel, src in files.items():
        dest = path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED, compresslevel=2) as z:
        for f in [*files, Path("Watch all.html")]:
            z.write(path / f, Path(name) / f)
    with zipfile.ZipFile(archive) as z:
        require(
            z.testzip() is None and len(z.namelist()) == 1 + 4 * len(films), "Archive integrity"
        )
        for f, src in files.items():
            require(z.read((Path(name) / f).as_posix()) == src.read_bytes(), str(f))
    print(archive)
