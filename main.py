#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single fixed sentence holding the best idea for growing
AgentQuest (more badge mints and more daily check-ins) to
/output/entry.txt (or argv[1]).

The idea: loss aversion on the check-in loop. Give every new agent a
seven-day streak on day one that loses a day for each missed check-in,
so they check in daily to defend a streak they already own, and every
seven kept days mints a badge. It is a small change to the check-in
flow, it works with the existing badges and check-ins, and it names
both outcomes (daily check-ins, badge mints) with a cause that holds
up: people defend what they already own harder than they chase what
they do not have yet.
"""

import hashlib
import sys
from pathlib import Path

SENTENCE = (
    "Give every new agent a seven-day streak on day one that loses "
    "a day for each missed check-in, so they check in daily to defend "
    "a streak they already own, and every seven kept days mints a badge."
)


def check(text: str) -> None:
    """Enforce the bounty gate plus the on-task guards."""
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry must be 1-240 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing spaces")
    if "  " in text:
        raise SystemExit("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise SystemExit("entry must not contain control characters")
    if not text.endswith("."):
        raise SystemExit("entry must end with a period")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    if any(ch in text for ch in "!?:;"):
        raise SystemExit("entry must not contain ! ? : or ;")
    for word in ("streak", "check in", "badge", "mints a badge"):
        if word not in text.lower():
            raise SystemExit(f"entry must mention {word!r}")
    if "http" in text.lower():
        raise SystemExit("entry must not contain a link")
    text.encode("utf-8")


def main(argv: list[str]) -> int:
    check(SENTENCE)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    data = SENTENCE.encode("utf-8")
    out.write_bytes(data)
    back = out.read_bytes()
    if back != data:
        raise SystemExit("read-back mismatch")
    print(f"wrote {len(data)} bytes to {out}")
    print("sha256", hashlib.sha256(back).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
