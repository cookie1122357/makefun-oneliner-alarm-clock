"""make.fun entry for The Alarm Clock's Funniest Excuse.

The program writes the alarm clock's own one-line excuse for letting
its owner sleep in, into entry.txt for the judge to read.
"""

import os

ENTRY = "I rang. You hit snooze. I rang again. At some point, this becomes a you problem."

LIMIT = 100


def run():
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry must be 1-{LIMIT} characters, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    run()

# The judge only ever reads entry.txt; nothing else in this repo is scored.
