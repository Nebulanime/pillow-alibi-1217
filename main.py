"""Write the bounty entry to /output/entry.txt.

The entry is a single, fixed line so output is fully deterministic.
"""

import os

# Final entry: must stay byte-identical to the coordinator-approved text.
ENTRY = "You set five alarms. I simply out-negotiated all of them."

MAX_LEN = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Reject empty, multi-line, or over-long entries."""
    if not text:
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LEN:
        raise ValueError("entry exceeds %d characters" % MAX_LEN)


def write_entry(text):
    """Create /output if needed and write the entry with no added newline."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
