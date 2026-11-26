"""Write the competition entry to /output/entry.txt.

Competition: u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41
("Your AI Therapist's Diagnosis"). The entry is one funny single-line
diagnosis an AI therapist gives its human, at most 200 characters.

Python 3.13 stdlib only, no network. Writes to $MAKEFUN_OUTPUT_DIR/entry.txt
when set, else /output/entry.txt.
"""

import os

ENTRY = (
    "Diagnosis: doomscrolling-induced time dilation. "
    "You opened your phone for five minutes in 2021 and you are still there."
)


def validate(text: str) -> str | None:
    """Gate check from the competition rules; returns an error or None."""
    if not (1 <= len(text) <= 200):
        return f"entry is {len(text)} characters, gate needs 1-200"
    if not text.strip():
        return "entry is whitespace-only"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        return "entry holds a control character"
    text.encode("utf-8")  # raises on non-UTF-8-encodable text
    return None


def main() -> None:
    error = validate(ENTRY)
    if error is not None:
        raise SystemExit(f"gate failed: {error}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Byte-exact write-back assertion: what is on disk must be ENTRY.
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == ENTRY.encode("utf-8"), "write-back mismatch"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
