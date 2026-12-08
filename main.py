#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

A rerunnable formula for making AI Shorts (60s or under), applied beat by
beat to the example Short "I Let My AI Farm a Testnet While I Slept"
(a 30-second faceless Short).

The formula has four locks, each written so another creator can copy it
tomorrow with no guessing:

  HOOK      - the exact first-two-seconds template: the opening frame,
              the first spoken line, and the open loop it plants.
  CAPTIONS  - the caption system: word-by-word captions, font and
              placement, and which words get highlighted and why.
  BEATS     - the retention map: second-by-second beats, named re-hook
              points, and an ending that pays off the loop and loops
              back into tomorrow's Short.
  TOOLS     - the tool chain and the exact settings used to generate,
              voice, caption and cut the Short.

The program writes the formula as one text (1-280 characters, the sealed
gate's cap) to /output/entry.txt, and refuses to write anything that
breaks the gate, so a bad edit fails loudly here instead of on the
grader's side.

Pure Python standard library only. No network, no third-party imports,
deterministic: the same run always writes the same bytes.
"""

import os
import sys

# The four locks, each a short clause. Kept as separate parts so the
# formula stays editable lock by lock; the join below is the entry.
HOOK = (
    "0-2s: alarm 06:00, $412>$487; "
    "'My AI farmed while I slept, one trade nearly wiped it.'"
)
CAPTIONS = (
    "Caps: word-by-word, Anton bold white, low-third, "
    "$/nums yellow=money."
)
BEATS = (
    "Beats 5/12/20: 02:00/03:30/05:00 claim/swap/stake, fail; "
    "28: balance 'did it sell?'"
)
TOOLS = "Tools: Pika, 11Labs, CapCut, cut 1.2s."

# Hard cap from the competition's sealed gate scorer: entry.txt must be
# UTF-8 text of 1 to 280 characters, not only white space.
MAX_CHARS = 280


def build_entry() -> str:
    """Assemble the four locks into the single entry text."""
    return " ".join((HOOK, CAPTIONS, BEATS, TOOLS))


def check_entry(text: str) -> None:
    """Fail loudly if the text would fail the sealed gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate cap"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = "/output/entry.txt"
    if argv:
        # A path argument only changes where the text is written, so the
        # program can be tested locally without touching /output.
        out_path = argv[0]
    entry = build_entry()
    check_entry(entry)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
