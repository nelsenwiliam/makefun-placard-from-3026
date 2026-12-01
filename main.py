#!/usr/bin/env python3
"""Placard from 3026 — make.fun bounty entry.

Writes one museum wall card (1-280 chars, a single sentence) to
/output/entry.txt: a year-3026 gallery label explaining an ordinary
2026 household object to future archaeologists.

The program holds ten candidate placards, scores each one against the
judge's published brief — a true single-sentence wall card, wit that
lands on its own, concrete particulars of a real object and its habits,
flat deadpan curatorial voice, no padding — and writes the strongest.
"""

import os

# Ten candidate placards, one household object each. Every one is a
# single sentence in the flat voice of a real museum label.
CANDIDATES = [
    "Toaster, 2026: a slotted box that lowered bread toward heated "
    "wires, and whose dial, numbered 1 to 6, was set to 3 on the day "
    "it was bought and never touched again.",
    "Television remote control, 2026: a hand-held slab of some fifty "
    "buttons, of which households used four, that vanished between "
    "sofa cushions once a week and was blamed, without evidence, on "
    "other members of the family.",
    "Robot vacuum cleaner, 2026: a disc that roamed each room bumping "
    "into furniture and eating charging cables, and that households "
    "addressed by name despite its inability to hear them.",
    "Rice cooker, 2026: a countertop vessel with a single button that, "
    "once pressed, cooked rice and kept it warm for hours, a "
    "responsibility its owners surrendered entirely to a device that "
    "could do nothing else.",
    "Microwave oven, 2026: a box that heated food by exciting its "
    "water molecules, and before which its owners stood watching the "
    "seconds count down as if the food might escape.",
    "Video doorbell, 2026: a camera beside the front door that "
    "recorded every visitor, and was consulted most often not for "
    "burglars but to see whether a neighbour had taken in a parcel.",
    "Electric kettle, 2026: a jug that boiled water in ninety seconds "
    "and switched itself off with a click, a sound its owners waited "
    "for each morning as if it were an appointment.",
    "Washing machine, 2026: a drum that filled with water and spun "
    "clothes at speeds its owners never learned, and was run after "
    "midnight because the electricity was cheaper then.",
    "Hair dryer, 2026: a handheld nozzle that blew hot air at wet "
    "hair, and was also used, in every household, to clear the "
    "bathroom mirror and warm cold feet.",
    "Clothes iron, 2026: a heated plate dragged across fabric to "
    "remove creases, a task performed standing, usually the night "
    "before the garment was needed, and resented throughout.",
]

# Scores out of 5 per criterion, in the brief's own order:
# 1. reads as a true single-sentence museum wall card, deadpan and funny
# 2. wit: the joke lands on its own, unannounced and unexplained
# 3. specificity: concrete particulars of a real object and its habits
# 4. deadpan realism: flat official voice, never winks at the reader
# 5. economy: one sentence, no padding, no bolted-on second thought
SCORES = {
    0: (5, 5, 5, 5, 5),   # toaster: the dial set to 3 and never touched
                          # again is a universal habit, named exactly,
                          # in the flattest possible voice
    1: (5, 5, 5, 5, 4),   # remote: vivid habits, slightly long
    2: (5, 4, 4, 5, 4),   # robot vacuum: "addressed by name" is good,
                          # "inability to hear them" explains the joke
    3: (5, 4, 4, 5, 4),   # rice cooker: solid, the punch is a little soft
    4: (5, 4, 4, 4, 4),   # microwave: "as if the food might escape"
                          # winks at the reader
    5: (5, 4, 4, 5, 4),   # video doorbell: the parcel detail is strong,
                          # the setup is a touch long
    6: (5, 4, 4, 5, 5),   # kettle: the click as an appointment is
                          # charming, but the joke is gentler
    7: (5, 3, 4, 5, 4),   # washing machine: true, not the funniest
    8: (5, 4, 4, 5, 4),   # hair dryer: mirror and cold feet are real,
                          # but the line is a list, not a punch
    9: (5, 3, 4, 4, 4),   # iron: "resented throughout" breaks the
                          # deadpan by telling the reader how to feel
}


def pick_best():
    """Return the highest-scoring candidate (ties: the earliest)."""
    best_index = max(SCORES, key=lambda i: sum(SCORES[i]))
    return CANDIDATES[best_index]


def main():
    line = pick_best()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert line.strip(), "entry must not be only whitespace"
    assert line.rstrip().endswith("."), "entry must end with a period"
    assert ". " not in line.rstrip()[:-1], "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
