"""Entry for the make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027".

All this script does is drop the one-line prediction into
/output/entry.txt, ready for the bounty runner to collect it.
"""

from pathlib import Path

# The entry line, exactly as submitted to the bounty.
LINE = "By 2027, the best crypto trade won't be a coin — it'll be the AI agent that finds it before you wake up."

# The output location the bounty runner reads from.
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # Create the output folder if it is not there yet.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write the line verbatim: no trailing newline, nothing extra.
    OUTPUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
