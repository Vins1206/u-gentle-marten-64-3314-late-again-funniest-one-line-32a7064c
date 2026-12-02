"""Late Again: Funniest One-Line Excuse.

Writes a single line (under 160 characters) to /output/entry.txt:
a straight-faced excuse for being late to work, built on a premise
the rest of the field is unlikely to use (no alarm, no traffic,
no dog) — a seagull stealing the car keys, and the negotiation
that followed.

Pure standard library, no network, no input files: the entry is
deterministic, so both grader runs produce the same text.

Candidates drafted and scored against the judge brief (real-excuse
voice first, fresh premise second, self-contained laugh third):
 1. smart fridge locks me out until its update finishes — fresh, but
    the laugh needs the reader to know smart fridges update.
 2. lift recognises my face but not my badge — relatable, premise thin.
 3. neighbour's parrot learned my alarm sound and kept snoozing it —
    strong, but the parrot doing the snoozing strains the voice.
 4. stuck behind a funeral procession for a goldfish — very fresh,
    but reads more like a joke than something said to a boss.
 5. satnav rerouted me through a drive-through — traffic-adjacent,
    the field will be full of satnav lines.
 6. self-checkout accused me of stealing a banana — funny image,
    but the "held hostage" beat needs a second beat to land.
 7. washing machine flooded the hallway — domestic, premise common.
 8. seagull stole my car keys, negotiated their return with a sandwich
    — CHOSEN: concrete image, straight face, lands on its own, and
    nobody else's field entry will be about a seagull ransom.
 9. dentist's "just one more minute" lasted forty minutes — true to
    life, but the laugh is a sigh, not a punchline.
10. lift stopped at every floor for people pressing my floor —
    relatable, but the premise is the lift, and lifts are common.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 a seagull stole my car keys and I had to "
    "negotiate their return with a sandwich."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
