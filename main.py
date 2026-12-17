"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one short text message to /output/entry.txt: the message a
houseplant sends its owner after a week without water. The comedy
comes from the plant's wounded dignity — a week of neglect, and the
only neighbour who checked in is the one plant that never needs
water at all.

The program is deterministic and uses only the standard library, so
the sandbox run always produces exactly the same single line.
"""

import os

# The entry line. It is kept under the 160-character gate with room
# to spare. It opens like a day counter ("day 7, still") so the week
# of neglect lands immediately, and the lowercase texting voice makes
# it read like a real SMS. Two beats stack: the cactus offering a
# sip (repeated in caps for the plant's disbelief), then the plant
# describing itself as a raisin with leaves, closed by the passive-
# aggressive "so yeah, no rush" a neglected texter would send.
LINE = (
    "day 7, still no water. the cactus just offered me a sip. "
    "THE CACTUS. i'm basically a raisin with leaves now, so yeah, no rush."
)

MAX_CHARS = 160


def entry_text() -> str:
    """Return the one-line complaint, checked against the gate."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry line is {len(text)} chars, gate is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
