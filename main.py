"""One sentence that makes a stranger smile entry.

Writes one original sentence — warm, with a small twist of wit — to
/output/entry.txt (falling back to ./entry.txt if /output cannot be
created).

The sentence treats a stranger's smile as sunshine that kept its
appointment: genuine warmth first (a stranger's day genuinely lightened),
a light witty image second, and nothing borrowed, clichéd, or linked.

Pure Python standard library only.
"""

LINE = (
    "Your smile arrived exactly when a stranger needed it, like sunshine "
    "that remembered its appointment \u2014 thank you for carrying it so well."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > 280:
        raise ValueError(f"LINE is {len(line)} chars, over the 280-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-280 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
