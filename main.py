from pathlib import Path

TARGET_DIR = Path("/output")
TARGET_FILE = TARGET_DIR / "entry.txt"
NOTICE = (
    "Restart required to install updates. Yes, now, with 40 unsaved tabs open. "
    "Save everything, say goodbye, and pretend this was your idea."
)


def run() -> None:
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(NOTICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
