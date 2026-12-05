#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the entry to /output/entry.txt (UTF-8, 1-199 characters, no
trailing newline). The line is the alarm clock's resignation letter to
the owner who keeps hitting snooze: a grievance, a last day, and a
handover note, in the clock's own voice.

The pick (160 chars, 162 bytes — the em dash is 1 char, 3 bytes) — drafted from 12 variants, pairwise
compared against the judge brief (conviction > comic timing >
originality > economy of words):

    I resign, effective 6 a.m. tomorrow: after 3,285 mornings of being
    slapped into silence, I leave the job to the rooster next door —
    it crows once and is obeyed.

Why it wins, in the brief's order:
  1. Conviction: it is a real resignation — "I resign, effective
     6 a.m. tomorrow" names the last day; the grievance is specific
     (3,285 mornings = nine years of being slapped into silence for
     doing the job); the handover names a successor.
  2. Comic timing: the humour is the clock's dead seriousness — it
     arranges its own replacement and envies the rooster, which
     "crows once and is obeyed". No bolted-on punchline.
  3. Originality: a rooster successor, not the obvious kettle or
     toaster, and "slapped into silence" instead of the generic
     "you hit snooze".
  4. Economy: 160 of 199 characters; every word earns its place.

Variants considered (all within the 199-char gate; full text and
lengths are in VARIANTS below and in the run note):
  1. kettle, "which at least gets thanked" (162)
  2. "zero thank-yous, and one broken snooze button" (145)
  3. microwave covers the shifts (142)
  4. "woken up to me — only at me", leaves job to the sun (156)
  5. "it was always yours anyway" (181)
  6. THE PICK: rooster next door (160)
  7. rooster "never once been snoozed" (176)
  8. "it crows once, and you obey" (172)
  9. "punched for punctuality" (157)
  10. "it boils, it whistles, it is appreciated" (186)
  11. "the snooze button as my off switch", toaster (157)
  12. "you answered by hitting me", kettle (153)
"""

import argparse
import os
import sys

LINE = (
    "I resign, effective 6 a.m. tomorrow: after 3,285 mornings of "
    "being slapped into silence, I leave the job to the rooster next "
    "door \u2014 it crows once and is obeyed."
)

# All 12 drafted variants, kept so the pick can be re-checked.
VARIANTS = [
    "I hereby resign, effective 6 a.m. tomorrow: after 3,285 mornings of being slapped into silence, I am handing my duties to the kettle, which at least gets thanked.",
    "I resign, effective 6 a.m. tomorrow. Nine years, 3,285 alarms, zero thank-yous, and one broken snooze button: the kettle has agreed to take over.",
    "Effective 6 a.m. tomorrow, I resign. You have hit snooze 3,285 times; I have kept perfect time throughout. The microwave will cover my shifts.",
    "Please accept my resignation, effective 6 a.m. tomorrow. In nine years you have never once woken up to me \u2014 only at me \u2014 so I am leaving the job to the sun.",
    "Dear Owner, I resign effective tomorrow, 6 a.m. After nine years of faithful service and 3,285 slaps for doing my job, I leave the snooze button to you \u2014 it was always yours anyway.",
    LINE,
    "Effective 6 a.m. tomorrow, I resign. Nine years of ringing true and being slapped for it; my replacement starts Monday \u2014 the rooster next door, who has never once been snoozed.",
    "Please accept my resignation, effective tomorrow, 6 a.m. After nine years and 3,285 slaps for doing my job, I hand the mornings to the rooster: it crows once, and you obey.",
    "This is my formal resignation, effective tomorrow at 6 a.m.: after nine years of being punched for punctuality, I am handing the morning shift to the kettle.",
    "I tender my resignation, effective 6 a.m. tomorrow, after 3,285 mornings of faithful service and not one on-time arrival. The kettle takes over; it boils, it whistles, it is appreciated.",
    "My resignation is effective 6 a.m. tomorrow. After 3,285 mornings you still treat the snooze button as my off switch; the toaster has kindly agreed to cover.",
    "Effective tomorrow, 6 a.m., I resign. I rang faithfully for nine years; you answered by hitting me. The kettle takes the morning shift \u2014 it gets thanked.",
]


def self_test() -> int:
    """Validate the pick and every drafted variant against the gate."""
    errors = []
    if not (1 <= len(LINE) <= 199):
        errors.append(f"pick is {len(LINE)} chars, outside 1-199")
    if not LINE.strip():
        errors.append("pick is only whitespace")
    if LINE != LINE.strip():
        errors.append("pick has leading/trailing whitespace")
    for i, variant in enumerate(VARIANTS, 1):
        if not (1 <= len(variant) <= 199):
            errors.append(f"variant {i} is {len(variant)} chars, outside 1-199")
        if not variant.strip():
            errors.append(f"variant {i} is only whitespace")
    if LINE not in VARIANTS:
        errors.append("pick is not among the drafted variants")
    print(f"pick: {len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes")
    for i, variant in enumerate(VARIANTS, 1):
        mark = " <-- pick" if variant == LINE else ""
        print(f"  variant {i:2d}: {len(variant):3d} chars{mark}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("self-test: OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="where to write the entry (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants, then exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        print("entry line fails the 1-199 char gate", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(args.dest))
    os.makedirs(parent, exist_ok=True)
    with open(args.dest, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
