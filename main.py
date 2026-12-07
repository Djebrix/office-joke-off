# SPDX-License-Identifier: MIT
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to entry.txt inside $ENTRY_OUTPUT_DIR (default
/output). Stdlib only, no network, deterministic.
"""

import os

JOKE = "The office printer only jams on deadline day, so IT promoted it to management for its perfect timing and zero output."

assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
assert JOKE.strip(), "joke must not be only whitespace"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be exactly one sentence"
assert "\n" not in JOKE, "joke must be a single line"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
