#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off entry.

Writes a single late-arrival excuse (one sentence, under 140
characters) to /output/entry.txt. Standard library only.
"""

import os

EXCUSE = "A goose stole my left shoe in the park, and I had to negotiate its return in breadcrumbs."


def main():
    excuse = EXCUSE.strip()
    assert "\n" not in excuse and 1 <= len(excuse) <= 140, "excuse must be one line of 1-140 chars"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


if __name__ == "__main__":
    main()
