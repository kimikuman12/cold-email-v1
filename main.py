#!/usr/bin/env python3
"""REPLY ENGINE — Cold Email For Any Product: 3 Subjects, 1 Trigger-Pain-Proof Opener, 1 CTA, 1 Day-3 Follow-Up, Under 1,000 Characters"""
import os

FORMULA = """COLD EMAIL FORMULA — copy, fill [brackets], send for any product

SUBJECTS (pick 1):
1. [Name], quick idea for [Company]
2. [Trigger] -> [Outcome] in [Time]?
3. Saw [Signal] — worth a look?

Hi [Name],

Saw [trigger: launch/hire/post/funding] at [Company] — congrats. Teams like yours usually hit [pain] when [moment], costing [time/money/metric].

[Product] helps [role] [outcome] by [mechanism], without [usual hassle]. [Peer company] used it to [proof: cut X by 30% in 2 weeks].

Open to a 12-min look [Tue/Wed] morning? I'll show exactly how it'd work for [Company] — if not relevant, I'll close the loop.

[Your name], [Role] at [Product]

FOLLOW-UP (Day 3, same thread):
[Name] — floating this up. Want a 60-sec example for [Company] instead of a call? Reply "send" and it's yours. If [pain] isn't a priority, say so and I'll stop.

RULE: 1 trigger + 1 pain + 1 proof + 1 CTA. Swap brackets; sell the outcome, never features. No proof? Offer a pilot — never invent numbers."""


def main() -> None:
    assert len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, over 1000"
    print(FORMULA)
    print(f"\n[{len(FORMULA)}/1000 chars]")
    # Local output next to this script, plus the make.fun /output path when writable.
    here = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(here, "output", "entry.txt"), "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(FORMULA + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
