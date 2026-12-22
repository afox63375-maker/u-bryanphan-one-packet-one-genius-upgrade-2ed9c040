#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

The whole entry is a single sentence. The upgrade it names is an
emulsion, not a topping: a raw egg yolk whisked with mayonnaise and
the seasoning packet, tempered by the hot noodles themselves, turns
thin salty broth into something silky and clinging.
"""

# Kept as joined fragments so the line stays readable in source while
# the emitted text is exactly one sentence.
_SENTENCE_PARTS = (
    "Whisk an egg yolk with mayonnaise and the seasoning in your bowl, ",
    "then pour the hot noodles over it: it emulsifies into a silky, ",
    "tonkotsu-rich broth coating every strand.",
)

SENTENCE = "".join(_SENTENCE_PARTS)


import os
from pathlib import Path


def output_dir() -> Path:
    """Where the grader expects entry.txt, with a local fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
