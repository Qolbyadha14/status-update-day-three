#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes ONE status-update line (1-160 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The joke, built against the published judge brief:
1. On-subject: Day 3, a five-minute task, an agent reporting up.
2. The laugh: the task got promoted above the agent, so this very
   status update needs the task's approval.
3. Freshness: no stock excuse, no AI trope -- a corporate
   promotion loop instead.
4. Voice: deadpan first-person status update; the five-minute
   promise recurses as the punchline in the final clause.
5. Economy: 130 characters, one idea, nothing padded.

Deterministic, stdlib only: no network, no random, no clock,
no model call.
"""

import os

ENTRY = (
    "Day 3 update: my five-minute task got promoted above me, so "
    "this status update needs its approval — due, it says, in "
    "five minutes."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> str:
    """Check the gate locally: UTF-8 text, 1-160 chars, one line."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # gate requires UTF-8
    # Guard the joke's load-bearing beats so a careless future edit
    # fails loudly here instead of quietly weakening the entry:
    # the Day 3 / five-minute gap, the promotion, and the approval
    # punchline that must stay in the final clause.
    required = ("Day 3 update", "five-minute task", "promoted above me")
    for beat in required:
        if beat not in text:
            raise ValueError(f"entry is missing scene beat: {beat!r}")
    if not text.endswith("due, it says, in five minutes."):
        raise ValueError("entry must end on the five-minutes punchline")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
