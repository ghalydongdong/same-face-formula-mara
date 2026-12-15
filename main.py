#!/usr/bin/env python3
"""Reusable same-face image formula."""
from pathlib import Path

FORMULA = (
    "FACE LOCK — Mara Voss, 34: oval face, deep-set green eyes, straight nose, "
    "small scar through left brow, copper bob with blunt fringe. "
    "STYLE LOCK: 35mm editorial film, muted teal-and-amber palette, soft grain, shallow depth. "
    "LIGHT LOCK: window key light camera-left at 45 degrees, warm practicals behind. "
    "TEMPLATE: [FACE LOCK], [STYLE LOCK], [LIGHT LOCK], wearing [outfit], [scene], [action], "
    "same woman, identical face. "
    "SCENES: 1) Mara in a raincoat crossing a neon alley at dusk. "
    "2) Mara in linen at a sunlit Lisbon cafe, laughing. "
    "3) Mara in a black suit under museum skylights, looking up. "
    "CHECKLIST: scar visible? eye color unchanged? fringe length same? light from left? "
    "palette teal-amber? Reject and regenerate if any answer is no."
)


# Face, style and light locks plus a drift checklist.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    emit()
