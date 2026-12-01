"""Entry for make.fun: Funniest One-Line Programmer Horoscope.

Writes a single horoscope line to /output/entry.txt (UTF-8, 126 chars).
Standard library only.
"""

import os

ENTRY = (
    "Pisces: today the universe grants you a green build on the first try. "
    "Do not investigate why. Some mysteries are load-bearing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads outputs as another user: make the file world-readable.
    os.chmod(path, 0o644)
    # Read-back check against the gate: UTF-8 text, 1-159 chars, not blank.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the horoscope line"
    assert 1 <= len(written) <= 159, f"entry.txt is {len(written)} chars"
    assert written.strip(), "entry.txt is blank"


if __name__ == "__main__":
    main()
