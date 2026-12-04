"""Seven-Day Desk-Break Plan.

Writes one original seven-day desk-break plan to /output/entry.txt:
one routine per day, five minutes or less, no equipment, at the desk.
Each day names the exact moves, how long to hold or repeat them, and
when in the workday to do them, and ends with a slow breathing reset.
"""

import os

TITLE = "Seven-Day Desk-Break Plan: 5-minute routine a day, no equipment."

# (minutes, routine line) — one routine per day, each five minutes or less.
DAYS = [
    (5, "Day 1, 10:00 - Neck and eyes: chin tucks 5x5 sec; ear-to-shoulder 20 sec/side; gaze at farthest window 20 sec; 4 breaths, in 4, out 6."),
    (5, "Day 2, 11:00 - Shoulders at the printer: roll back 10x, forward 10x; shoulder-blade squeeze 5x5 sec; stand tall; 4 breaths."),
    (5, "Day 3, after lunch - Wrists: prayer stretch 15 sec, reverse prayer 15 sec; finger spreads then fists 10x; shake hands 10 sec; 4 slow breaths."),
    (5, "Day 4, 15:00 - Seated twist: feet flat, twist right, holding chair arm, 20 sec, then left; sit tall, chin level; 5 slow breaths."),
    (5, "Day 5, 16:30 - Calves at the water cooler: toe rises 10x; ankle circles 10x each foot; walk to the cooler; 4 slow breaths."),
    (5, "Day 6, 10:00 - Chest opener in the doorway: forearms on frame, step in, hold 20 sec x2; shoulder rolls back 5x; 5 slow breaths."),
    (5, "Day 7, afternoon - Full reset: walk round the room 2 min, arms swinging; neck rolls 5x each way; look far, then near, 20 sec; 6 breaths, in 4, out 6."),
]

ENTRY = TITLE + "\n" + "\n".join(line for _, line in DAYS)


def main():
    if len(DAYS) != 7:
        raise ValueError(f"Plan must have 7 days, got {len(DAYS)}")
    for i, (minutes, _) in enumerate(DAYS, start=1):
        if minutes > 5:
            raise ValueError(f"Day {i} break is {minutes} minutes, must be <= 5")
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"Entry must be 1-1000 characters, got {len(ENTRY)}")
    if ENTRY.strip() == "":
        raise ValueError("Entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
