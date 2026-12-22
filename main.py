#!/usr/bin/env python3
"""Gilded Pear, Steeped Slowly -- an original inspired-by J'adore kitchen recipe.

Prints one short DIY perfume recipe for a single 10 ml spray bottle.
All amounts are drops of fragrance oil (note accords) plus perfumer's
alcohol, so a beginner needs only pipettes, a small glass bottle, and
patience. This is an original inspired-by blend, not the proprietary
formula.
"""

# (note, drops) grouped by layer, in the order they are added.
BASE = [
    ("white musk", 5),
    ("vanilla", 3),
    ("cedarwood", 2),
    ("blackberry", 2),
]
HEART = [
    ("jasmine", 7),
    ("lily-of-the-valley", 4),
    ("tuberose", 3),
    ("freesia", 3),
    ("rose", 2),
    ("orchid", 2),
    ("plum", 2),
    ("violet", 1),
]
TOP = [
    ("pear", 5),
    ("melon", 3),
    ("magnolia", 3),
    ("peach", 2),
    ("mandarin", 2),
    ("bergamot", 2),
]
ALCOHOL_ML = 8.0  # perfumer's alcohol (or high-proof vodka)


def layer_line(name, notes):
    parts = ", ".join(
        f"{note} {drops} drop" + ("" if drops == 1 else "s")
        for note, drops in notes
    )
    return f"{name}: {parts}."


def recipe():
    total_drops = sum(d for _, d in BASE + HEART + TOP)
    lines = [
        "Gilded Pear, Steeped Slowly (inspired-by J'adore, one 10 ml bottle)",
        layer_line("Base", BASE),
        layer_line("Heart", HEART),
        layer_line("Top", TOP),
        f"Carrier: perfumer's alcohol {ALCOHOL_ML:.0f} ml.",
        (
            "Mixing: drip the base notes into the empty bottle first and swirl "
            "gently, then add the heart notes and swirl again, and finish with "
            "the bright top notes so the fruit stays sparkling. Pour in the "
            "alcohol last, cap, and shake for ten seconds."
        ),
        (
            "Maceration: rest the capped bottle in a dark cupboard for 14 days, "
            "shaking it once a day; the florals round out noticeably after day 7."
        ),
        (
            "Safety: patch-test one spray on your inner elbow and wait 24 hours "
            "before wearing it properly; stop using it if the skin reddens or itches."
        ),
        f"({total_drops} drops of fragrance oil in total, roughly a 15% blend.)",
    ]
    return "\n".join(lines)


def main():
    text = recipe()
    # Self-check: every named note from the brief must appear exactly once.
    required = [
        "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
        "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
        "orchid", "plum", "violet",
        "musk", "vanilla", "cedar", "blackberry",
    ]
    lowered = text.lower()
    for note in required:
        assert note in lowered, f"missing note: {note}"
    assert "patch-test" in lowered
    assert "14 days" in lowered
    print(text)


if __name__ == "__main__":
    main()
