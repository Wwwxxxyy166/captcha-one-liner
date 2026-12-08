"""Entry for the make.fun bounty "Funniest CAPTCHA One-Liner".

The whole program is one small step: put the entry line into
/output/entry.txt where the bounty runner looks for it.
"""

from pathlib import Path

# The entry line, exactly as submitted to the bounty.
LINE = "Prove you're human by selecting all the traffic lights — and also, quietly, all your remaining patience."

# The folder and file the bounty runner expects.
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    # Ensure the output folder is present before writing.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Write the line word for word: no trailing newline, no extra files.
    OUTPUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
