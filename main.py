from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"
POPUP = (
    "Restart required to install updates. Yes, now, with 40 unsaved tabs open. "
    "'Remind me later' is decorative; we both know how this ends."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(POPUP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
