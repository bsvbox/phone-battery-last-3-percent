import os
from pathlib import Path

ENTRY = (
    "You're spending my last 3% recording 'I'm five minutes away' "
    "from your own couch, beside the charger you ignored."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or len(ENTRY.split()) > 25:
        raise ValueError("entry must be 1-200 characters and at most 25 words")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
