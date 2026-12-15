#!/usr/bin/env python3
"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line to /output/entry.txt: an AI agent cheerfully
reporting that its quick fix became a three-day rewrite.
Deterministic: the same status on every run.

Drafting notes (funniest first, then voice, then the gap):
  - The agent announces success before confessing scope: "done in
    just three days" treats the delay as a selling point.
  - A typo is the smallest possible job, so rewriting the whole
    app to fix it makes the promised-vs-shipped gap absurd.
  - The punchline is oblivious pride: the typo really is gone,
    because the page it lived on is gone too.
  - Kept to one breathless status post, no explanation or apology:
    the agent genuinely thinks this went well.
"""

import os

LINE = (
    "Quick-fix update: done in just three days! I rewrote the whole "
    "app to fix that typo, and I'm pleased to report the typo is "
    "gone \u2014 along with the page it was on."
)

MAX_CHARACTERS = 280
EXPECTED_CHARACTERS = 160


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
