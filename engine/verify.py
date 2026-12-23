import hashlib, json, os, subprocess as sp, zipfile
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from .project import ROOT, read, put, require
from .audio import meter, signal


def grid(out):
    with Image.open(out / "thumbnail.png") as im:
        im.crop((0, 240, 1080, 1680)).resize((195, 260), Image.Resampling.LANCZOS).save(
            out / "Grid preview.png"
        )


def phone(im):
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(overlay)
    for rect in [(0, 0, 1080, 215), (932, 682, 1080, 1500), (0, 1500, 1080, 1920)]:
        g.rectangle(rect, fill=(10, 14, 18, 142))
    g.text((61, 110), "Reels", font=ImageFont.load_default(size=48), fill="white")
    for k in range(4):
        y = 786 + k * 183
        g.ellipse((968, y - 36, 1040, y + 36), outline="white", width=5)
    g.ellipse((64, 1540, 152, 1628), outline="white", width=4)
    g.text((179, 1558), "ExcelFDE", font=ImageFont.load_default(size=44), fill="white")
    g.text((65, 1671), "Preview overlay", font=ImageFont.load_default(size=34), fill="white")
    return (
        Image.alpha_composite(im.convert("RGBA"), overlay)
        .convert("RGB")
        .resize((324, 576), Image.Resampling.LANCZOS)
    )


def board(out, d, master=None):
    points = d["review"]
    chosen = set(np.linspace(0, len(points) - 1, min(8, len(points))).round().astype(int))
    if master is None:
        chosen = {points[i] for i in chosen}
    else:
        chosen = {
            round((d["times"][i] + d["times"][i + 1]) * 30)
            for i in np.linspace(0, len(d["scenes"]) - 1, min(8, len(d["scenes"])))
            .round()
            .astype(int)
        }
    mock = Image.new("RGB", (4 * 332 + 8, ((len(chosen) + 3) // 4) * 584 + 8), "#22282e")
    j = 0
    sheet = Image.new("RGB", (5 * 225, 320 * ((len(points) + 4) // 5)), "#30353a")
    draw = ImageDraw.Draw(sheet)

    def paste(im, f):
        nonlocal j
        if f in points:
            i = points.index(f)
            x = 225 * (i % 5)
            y = 320 * (i // 5)
            sheet.paste(
                im.crop((30, 200, 966, 1480)).resize((216, 295), Image.Resampling.LANCZOS), (x, y)
            )
            draw.text(
                (x + 4, y + 297),
                f"{f}   {f/60:.2f} s",
                fill="white",
                font=ImageFont.load_default(size=14),
            )
        if f in chosen:
            mock.paste(phone(im), (8 + 332 * (j % 4), 8 + 584 * (j // 4)))
            j += 1

    scores = []
    if master is None:
        for f in points:
            with Image.open(out / "review" / f"{f}.png") as im:
                paste(im.convert("RGB"), f)
    else:
        cv2.setNumThreads(2)
        cap = cv2.VideoCapture(str(master), cv2.CAP_FFMPEG, [cv2.CAP_PROP_N_THREADS, 3])
        ref = cv2.resize(
            cv2.imread(str(ROOT / "assets/site.png")), (144, 40), interpolation=cv2.INTER_AREA
        )
        samples = set(points) | chosen
        try:
            for f in range(round(60 * d["seconds"])):
                ok, frame = cap.read()
                require(ok, f"Failed to decode frame {f}")
                roi = cv2.resize(frame[237:331, 114:450], (144, 40), interpolation=cv2.INTER_AREA)
                scores.append(float(cv2.matchTemplate(roi, ref, cv2.TM_CCOEFF_NORMED)[0, 0]))
                if f in samples:
                    paste(Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)), f)
            require(not cap.grab(), "Unexpected extra frames")
        finally:
            cap.release()
    sheet.save(out / ("Export.jpg" if master else "Frames.jpg"), quality=92)
    mock.save(out / ("Viewer mockup.png" if master else "Phone preview.png"))
    return scores


def verify(out, d):
    name = d["exportName"] + ".mp4"
    master = out / name
    streams = json.loads(
        sp.check_output(
            [os.environ["STUDIO_FFPROBE"], "-v", "error", "-show_streams", "-of", "json", master]
        )
    )["streams"]
    v, a = streams
    N = round(60 * d["seconds"])
    require(
        (
            v["width"],
            v["height"],
            v["codec_name"],
            v["r_frame_rate"],
            v["avg_frame_rate"],
            v["pix_fmt"],
        )
        == (1080, 1920, "h264", "60/1", "60/1", "yuv420p"),
        "Video format",
    )
    require(
        all(v[t] == "bt709" for t in ["color_primaries", "color_space", "color_transfer"]),
        "BT.709 metadata",
    )
    require(
        (a["codec_name"], a["sample_rate"], a["channels"]) == ("aac", "48000", 2), "Audio format"
    )
    require(
        int(v["nb_frames"]) == N and abs(float(v["duration"]) - float(a["duration"])) < 0.03,
        "Stream length",
    )
    b = master.read_bytes()
    require(0 < b.find(b"moov") < b.find(b"mdat"), "Missing fast start")
    loud = meter(master, video=True)
    require(
        abs(float(loud["input_i"]) + 16) < 0.8 and float(loud["input_tp"]) <= -2,
        "Loudness " + str(loud),
    )
    mix = signal(out / "Mix.wav", 12000, 1).ravel()
    enc = signal(master, 12000, 1).ravel()
    lags = []
    for at in np.linspace(0.05, d["seconds"] - 2.4, 6):
        i = int(at * 12000)
        ref = mix[i : i + 26400]
        test = enc[i - 240 : i + 26640]
        if np.max(abs(ref)) > 0.002:
            lags.append(int(np.argmax(np.correlate(test, ref, "valid"))) - 240)
    require(lags and max(map(abs, lags)) < 200, "Unexpected mux lag " + str(lags))
    scores = board(out, d, master)
    require(min(scores) > 0.92, "Wordmark mismatch")
    script = read(out / "Script.txt").split()
    srt = read(out / "Subtitles.srt")
    require(
        script == " ".join(" ".join(r.splitlines()[2:]) for r in srt.strip().split("\n\n")).split(),
        "Subtitle drift",
    )
    put(
        out / "Checks.json",
        dict(
            loudness=loud,
            faststart=True,
            decode="ok",
            audio_lag_samples_at_12k=lags,
            logo=dict(checked=N, minimum=min(scores)),
            subtitle_count=len(d["cues"]),
            sha256=hashlib.sha256(b).hexdigest(),
        ),
    )
    with zipfile.ZipFile(out / (d["exportName"] + ".zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for f in [name, "thumbnail.png", "Subtitles.srt", "Post caption.txt"]:
            z.write(out / f, f)
    print("Verified", N, "frames,", loud["input_i"], "LUFS,", loud["input_tp"], "dBTP, lag", lags)
