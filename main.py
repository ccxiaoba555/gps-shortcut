#!/usr/bin/env python3
"""The GPS Swears It Was a Shortcut.

Writes the GPS's single-line excuse (<=200 characters) to
/output/entry.txt. The voice is the GPS itself: smug, defensive,
caught red-handed and blaming everyone else -- the map it trusts,
and a wedding at the lake that took the whole road without ever
inviting it. Deterministic: the same single line on every run,
no network, no input.
"""

import os

MAP_CLAIM = (
    "That flooded cul-de-sac is a shortcut on the map I trust: "
    "dry asphalt, zero traffic, three stars."
)
BLAME = (
    "If the lake wedding wanted the whole road, "
    "it should have invited me, not detoured me."
)
EXCUSE = f"{MAP_CLAIM} {BLAME}"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
