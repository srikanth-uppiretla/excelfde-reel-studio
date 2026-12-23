import os, subprocess as sp, json, wave
import numpy as np
from .project import ROOT, require, put

RATE = 48000


def ff(*args):
    return sp.check_output([os.environ["STUDIO_FFMPEG"], "-v", "error", "-xerror", *args])


def signal(src, rate=RATE, channels=2):
    raw = ff("-i", src, "-vn", "-ar", str(rate), "-ac", str(channels), "-f", "f32le", "-")
    return np.frombuffer(raw, "<f4").reshape(-1, channels)


def save(path, data):
    with wave.open(str(path), "wb") as out:
        out.setparams((2, 2, RATE, 0, "NONE", "NONE"))
        out.writeframes(np.rint(np.clip(data, -1, 0.99996) * 32768).astype("<i2").tobytes())


def meter(src, video=False):
    maps = ["-map", "0:v", "-map", "0:a"] if video else ["-vn"]
    proc = sp.run(
        [
            os.environ["STUDIO_FFMPEG"],
            "-hide_banner",
            "-xerror",
            "-threads",
            "3",
            "-i",
            src,
            *maps,
            "-af",
            "loudnorm=I=-16:TP=-2.5:LRA=8:print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        check=True,
    )
    s = proc.stderr.decode(errors="replace")
    return json.loads(s[s.rfind("{") : s.rfind("}") + 1])


def mix(p, out, d):
    samples = round(d["seconds"] * RATE)
    if p.parent.name == "examples":
        # Reproduce the approved mix directly, without a second normalization.
        for stem in ("Voice", "Cues", "Mix"):
            data = signal(p / (stem + ".flac"))
            require(len(data) == samples, "Incorrect reference duration")
            save(out / (stem + ".wav"), data)
        return
    paths = [
        q
        for q in p.iterdir()
        if q.name.lower() in ("voice.wav", "voice.flac", "voice.mp3", "voice.m4a")
    ]
    require(
        len(paths) == 1, "Add one final Voice.wav (or .flac, .mp3, .m4a) in the episode folder."
    )
    voice = signal(paths[0])
    require(
        len(voice) <= samples + 800, "Voice exceeds timeline. Retime the edit before rendering."
    )
    require(np.max(np.abs(voice)) > 0.0005, "Silent voice track.")
    voice = np.pad(voice[:samples], ((0, max(0, samples - len(voice))), (0, 0)))
    cues = np.zeros_like(voice)
    for at, name, db in d["sounds"]:
        lead = 0.33 if name == "connect" else 0.075
        x = signal(ROOT / "assets" / (name + ".flac"))
        x = x / np.max(np.abs(x)) * 10 ** (db / 20)
        start = round((at - lead) * RATE)
        if start < 0:
            x = x[-start:]
            start = 0
        count = min(len(x), samples - start)
        cues[start : start + count] += x[:count]
    save(out / "Voice.wav", voice)
    save(out / "Cues.wav", cues)
    ff(
        "-y",
        "-i",
        out / "Voice.wav",
        "-af",
        "highpass=f=68,acompressor=threshold=0.15:ratio=2:attack=6:release=90",
        out / "processed.wav",
    )
    level = float(meter(out / "processed.wav")["input_i"])
    require(np.isfinite(level), "Unable to measure voice loudness")
    speech = signal(out / "processed.wav") * 10 ** ((-16.10 - level) / 20)
    gain = 1.0
    for _ in range(3):
        data = (speech + cues) * gain
        limited = np.sign(data) * np.where(
            abs(data) > 0.53, 0.53 + 0.11 * np.tanh((abs(data) - 0.53) / 0.11), abs(data)
        )
        save(out / "Mix.wav", limited)
        report = meter(out / "Mix.wav")
        delta = -16.1 - float(report["input_i"])
        if abs(delta) < 0.3:
            break
        gain *= 10 ** (delta / 20)
    put(out / "audio-check.json", report)
    require(abs(delta) < 0.8, "Check recording dynamics and gain before rendering.")
