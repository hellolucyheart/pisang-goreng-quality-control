"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt.
The line names a dish and the single trick that makes it taste
like home, in at most 200 characters.
"""

import os

# Draft candidates considered before settling on the final line:
# - Tomato eggs with brick-red oil and a dad who "just tastes" half.
# - Indomie goreng kept glossy with two spoonfuls of noodle water.
# - Sambal terasi toasted until the neighbours know.
# The banana fritters won: a countable trick (rest the batter
# 10 minutes), a sensory payoff (lacy, crackling, amber edges),
# and a family joke that grows out of the cooking itself.
ENTRY = (
    "Mum's pisang goreng: rest turmeric batter 10 minutes, fry ripe "
    "bananas until the edges lace, crackle and turn amber, then "
    "guard the plate\u2014Dad calls the first three 'quality control.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
