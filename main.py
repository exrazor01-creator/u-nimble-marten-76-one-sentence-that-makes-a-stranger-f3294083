"""One sentence that makes a stranger smile entry.

Writes one original sentence — warm, with a small twist of wit — to
/output/entry.txt (falling back to ./entry.txt if /output cannot be
created).

Revision: the first draft thanked a stranger for a smile "a stranger
needed", which mixed up who the stranger is — the reader IS the
stranger. The revised sentence fixes the perspective: the speaker is
the stranger whose day was brightened, speaking directly to the
reader. Warmth first (a whole day made brighter by someone unknown),
wit second (treating that everyday kindness as a superpower the reader
did not even have to try to use), and nothing borrowed, clichéd, or
linked.

Pure Python standard library only.
"""

LINE = (
    "You walked in as a complete stranger and somehow made my whole day "
    "brighter \u2014 that's a superpower, and you didn't even have to try."
)


import os
import re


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
    # One sentence only: exactly one terminal full stop, at the end, and
    # no other sentence-ending punctuation inside it.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("LINE must be exactly one sentence ending in '.'")
    if "!" in line or "?" in line:
        raise ValueError("LINE must be exactly one sentence (no '!' or '?')")
    # No links and no wallet addresses, per the bounty rules.
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("LINE must not contain a link")
    if re.search(r"0x[0-9a-fA-F]{40}", line):
        raise ValueError("LINE must not contain a wallet address")


def main() -> None:
    validate(LINE)
    try:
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
