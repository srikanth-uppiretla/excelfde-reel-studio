"""One entry point for Codex, Windows, macOS and Linux."""

import os, shutil, subprocess as sp, sys, venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
VENV = ROOT / ".venv"
PY = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
os.environ.update(
    PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PLAYWRIGHT_BROWSERS_PATH=str(ROOT / ".browsers")
)
os.environ.pop("NODE_PATH", None)
os.environ.pop("PYTHONPATH", None)
sys.dont_write_bytecode = True


def call(*args):
    sp.run(args, check=True)


def setup():
    if not (3, 10) <= sys.version_info[:2] <= (3, 13):
        raise SystemExit("Use Python 3.10 through 3.13, preferably 3.12.")
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm or not shutil.which("node"):
        raise SystemExit("Install Node.js 24 with npm, then run setup again.")
    if int(sp.check_output(["node", "-p", "process.versions.node.split('.')[0]"])) < 22:
        raise SystemExit("Use Node.js 24.")
    if not PY.is_file():
        venv.create(VENV, with_pip=True)
    call(
        PY,
        "-m",
        "pip",
        "install",
        "--disable-pip-version-check",
        "--only-binary=:all:",
        "-r",
        "requirements.txt",
    )
    call(npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund")
    if sp.run(["node", "engine/browser.cjs"], capture_output=True).returncode:
        call("node", "node_modules/playwright/cli.js", "install", "chromium")
    call(PY, "studio.py", "doctor")


def main():
    if sys.argv[1:] == ["start"]:
        setup()
        call(PY, "studio.py", "test")
        call(PY, "studio.py", "preview", "05")
        print("Studio ready. See Phone preview.png in the folder above.")
        return
    if sys.argv[1:] == ["setup"]:
        return setup()
    if not PY.exists() or not (ROOT / "node_modules/playwright").is_dir():
        raise SystemExit("Run studio.py setup first. See README.md.")
    if Path(sys.prefix).resolve() != VENV.resolve():
        return call(PY, "studio.py", *sys.argv[1:])
    if not sys.flags.utf8_mode:
        return call(PY, "-X", "utf8", "studio.py", *sys.argv[1:])
    from engine.pipeline import main as run

    run()


if __name__ == "__main__":
    try:
        main()
    except sp.CalledProcessError as e:
        sys.exit(e.returncode)
    except (ValueError, FileNotFoundError, FileExistsError) as e:
        sys.exit(str(e))
