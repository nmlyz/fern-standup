#!/usr/bin/env python3
"""fern-standup: one line about a fern, written to one file.

No network, no randomness, and no clock reading: every run produces
exactly the same bytes.
"""

import os
import sys

MAX_CHARS = 280

TEXT = (
    "I asked my agent to water the plants; it spawned three subagents, "
    "and now the fern has a standup, a roadmap, and a performance review."
)


def audit(text):
    """Return a list of gate violations for the line."""
    violations = []
    if not 1 <= len(text) <= MAX_CHARS:
        violations.append("the line is outside the 1-280 character gate")
    if not text.strip():
        violations.append("the line is only white space")
    if "\n" in text:
        violations.append("the line is not a single line")
    for anchor in ("water the plants", "three subagents", "the fern",
                   "performance review."):
        if anchor not in text:
            violations.append(f"the line lost its {anchor} beat")
    if not text.endswith("performance review."):
        violations.append("the line does not close on its last beat")
    return violations


def main():
    violations = audit(TEXT)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = TEXT.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the line")
    print(f"line ready: {len(TEXT)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
