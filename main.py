#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty
u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, at the desk. Every day names exact moves with hold/repeat
counts and a time of day, and covers stretches, eye rest, posture work
and a breathing reset. All movements are gentle, seated or supported,
with a stop-if-it-hurts note, so a beginner can follow it cold.

No network, no randomness, no timestamps: running it twice writes
identical bytes.
"""

import os
from pathlib import Path

ENTRY = (
    "SEVEN-DAY DESK-BREAK PLAN - 5 min/day, no equipment. "
    "Move gently; stop if it hurts.\n"
    "D1 10:30 NECK: shoulder rolls back x10; ear to shoulder 15s/side; "
    "chin tucks x10; far gaze 20s; breathe 4-in, 6-out x4.\n"
    "D2 11:00 SHOULDERS: arm circles x10 each way; shrug up, hold 5s, "
    "drop x5; hands behind back, lift 10s; blink x10; "
    "breathe 4-in, 6-out x4.\n"
    "D3 14:00 BACK: seated twist, hold 15s each side; reach up, "
    "stretch 10s; seated cat-cow x5; far gaze 20s; breathe 4-in, 6-out x4.\n"
    "D4 15:30 POSTURE: sit tall, shoulders down; palms on desk, press "
    "10s x3; stand, hands on hips, lean back 5s x3; far gaze 20s; "
    "breathe 4-in, 6-out x4.\n"
    "D5 10:30 HANDS: fingers wide 5s x5; wrist circles x10 each "
    "way; fist, then open x10; far gaze 20s; breathe 4-in, 6-out x4.\n"
    "D6 11:30 LEGS: seated march x10; ankle circles x10 each foot; stand, "
    "hold your chair, calf raises x10; far gaze 20s; breathe 4-in, "
    "6-out x4.\n"
    "D7 16:00 RESET: favourite move from each day, 30s each; far "
    "gaze 20s; breathe 4-in, 6-out x6. Repeat next week!"
)


def output_dir() -> Path:
    return Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
