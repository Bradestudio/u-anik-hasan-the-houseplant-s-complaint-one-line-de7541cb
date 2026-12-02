"""The Houseplant's Complaint, One Line — make.fun bounty entry.

Writes one line (85 chars, 15 words) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The line is a deadpan accusation in the plant's own voice: the owner
bought three new plants this week while the old one sat there drying
out. No "water me" plea, no drama-queen bit, no photosynthesis joke —
the fresh angle is replacement: the owner keeps shopping for plants
instead of watering the one he has. The plant's character is in the
image — a houseplant quietly turning into kindling — and the twist
lands on the last word.
"""

import os
import sys

ENTRY = (
    "You bought three new plants this week while I sat here "
    "quietly turning into kindling."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        # A double space reads as a typo in a message typed by a real
        # plant, and it wastes a character the punchline could use.
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(text))
    if len(text.split()) > 20:
        sys.exit("entry must be at most 20 words, got %d"
                 % len(text.split()))
    if text.count("kindling") != 1:
        # The punchline word must appear exactly once, at the end.
        sys.exit("entry must land the kindling twist exactly once")
    if not text.startswith("You bought three new plants"):
        sys.exit("entry must open with the owner's fresh neglect")
    if not text.endswith("kindling."):
        # The twist must land on the last word: the plant drying out
        # into kindling while its owner shops for replacements.
        sys.exit("entry must end with the twist word kindling")
    if "three new plants" not in text:
        sys.exit("entry must name the fresh neglect")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, %d words, 1 line)"
          % (path, len(text), len(data), len(text.split())))


if __name__ == "__main__":
    main()
