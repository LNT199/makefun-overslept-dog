"""An oversleeping excuse in three beats.

Setup: the dog buries the phone just before the first alarm.
Escalation: he guards the spot like buried treasure, so nobody digs it up.
Punchline: every alarm still fires on time, only muffled underground.
"""

import os

LINE = "My dog buried my phone at 5:58, guarded it like a bone, and all three alarms rang underground until noon."


def checked_line(line, cap=120):
    """Return the excuse unchanged, or raise if it breaks the character cap."""
    if len(line) > cap:
        raise ValueError(f"excuse is {len(line)} characters, over the {cap} cap")
    return line


def main():
    line = checked_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
