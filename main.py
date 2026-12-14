import os
from pathlib import Path

ENTRY = "3:07 a.m. You whispered 'just checking' to the cold spaghetti, ate it with your fingers in my light, so I told the takeout menu on my door you're single now."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
