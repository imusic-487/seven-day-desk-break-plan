"""Seven-Day Desk-Break Plan entry writer.

Writes the plan text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13 stdlib only, deterministic, no network.
"""

import os

ENTRY = """Seven-Day Desk-Break Plan. No equipment, 4-5 min a day at your desk. Move gently; stop if it hurts.
Day 1 \u2014 10:30, eyes & neck: look 20 ft away 20s, blink 10x, shoulder rolls 10x, head turns 5s a side. Breathe 4 in, 6 out, 30s.
Day 2 \u2014 11:00, shoulders: shrug up, hold 5s, 5x; blade squeeze 5s, 5x; arm circles 10x both ways. Breathe 4 in, 6 out, 30s.
Day 3 \u2014 14:00, back: sit tall, arch 5s, 5x; twist, hold 10s each side; stand, reach up 10s. Breathe 4 in, 6 out, 30s.
Day 4 \u2014 10:30, eyes & posture: look 20 ft away 20s, 3x; chin tucks, hold 3s, 10x; sit tall 30s. Breathe 4 in, 6 out, 30s.
Day 5 \u2014 15:00, wrists & hands: arm out, fingers back, hold 10s each; fist, spread fingers 10x; shake hands. Breathe 4 in, 6 out, 30s.
Day 6 \u2014 11:00, legs: stand, march 30s; calf raises 10x, hold 2s; seated leg lifts, hold 5s, 5x each. Breathe 4 in, 6 out, 30s.
Day 7 \u2014 16:00, full reset: best move of each day, 30s each; shoulder rolls 10x; look far away 20s. Breathe 4 in, 6 out, 60s."""


def get_entry():
    """Return the seven-day desk-break plan text."""
    return ENTRY


def write_entry():
    """Write the plan to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    text = get_entry()
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry must be 1-1000 non-blank characters")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
