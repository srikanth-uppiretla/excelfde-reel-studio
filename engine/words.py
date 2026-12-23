from .project import ROOT, put, require
from .audio import signal


def words(out):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise ValueError("Install optional requirements-words.txt in .venv first")
    require((out / "Voice.wav").exists(), "Run mix first.")
    m = WhisperModel(
        "base.en", device="cpu", compute_type="int8", download_root=str(ROOT / ".models")
    )
    segments, _ = m.transcribe(
        signal(out / "Voice.wav", 16000, 1).ravel(),
        word_timestamps=True,
        language="en",
        initial_prompt="ExcelFDE, FDE, API, SQL, Python.",
    )
    put(
        out / "words-draft.json",
        [[w.start, w.end, w.word.strip()] for s in segments for w in s.words],
    )
    print(out / "words-draft.json")
