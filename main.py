"""Entry for make.fun bounty "Funniest CAPTCHA One-Liner".

Writes the one-line entry to /output/entry.txt.
No network, no input files, no environment secrets: fully deterministic.
"""

import os

LINE = "Prove you're human by selecting all the traffic lights — and also, quietly, all your remaining patience."


def main() -> None:
    # The grader provides /output, but creating it if missing keeps the
    # program runnable anywhere without changing its output.
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file holds (verified deterministic)
    # precisely the 104 characters of the entry and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
