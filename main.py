#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one 7-day desk-break plan (one routine a day, 5 minutes or less,
no equipment) to /output/entry.txt. Deterministic, stdlib only, no network.
"""
import os

ENTRY = """Seven Days, Five Minutes: The Desk Reset
One routine a day, at the time shown. Move gently; stop if anything hurts.

Day 1 - Neck & shoulders, 9:30am: Roll shoulders back 10x, forward 10x. Ear to right shoulder, hold 15s; left, 15s. Chin tucks: pull chin straight back, hold 5s, 8x.
Day 2 - Eyes, 11am: Look 6m away 20s, 6x. Blink slowly 10x. Palms over closed eyes, 30s.
Day 3 - Back, after lunch: Seated twist right 20s; left 20s. Stand, hands on hips, gentle back bend 5s, 5x. Shoulder-blade squeeze 5s, 10x.
Day 4 - Breathing, 3pm: In 4s, hold 4s, out 6s, 6 rounds. Drop shoulders on each exhale.
Day 5 - Hands & wrists, 10am: Fingers wide 5s, fists 5s, 8x. Wrist circles 10x each way. Shake hands loose 20s.
Day 6 - Posture, 2pm: Sit tall, feet flat, screen at eye level. Chin tucks 5s, 8x. March in place 30s. Wall angels: back to wall, slide arms down slowly, 10x.
Day 7 - Full reset, 4pm: 10 shoulder rolls, 20s eye rest, 20s twist each side, 6 slow breaths. Done - repeat next week."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
