"""Drama Queen Houseplant entry.

Writes one dramatic, funny line in the voice of a houseplant that has
not been watered to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The line: a plant that has kept count of the neglect (day 12, no water)
and has responded the only way a dignified houseplant can, by updating
its will. The sunny windowsill goes to the neighbor who waters things;
the owner inherits nothing but the guilt. Neglect is clear in the
opening, the stakes are a will and an inheritance, the laugh comes from
the absurd precision and the turn at the end, and the voice stays one
formal, wounded, very deliberate plant throughout.
"""

import os

ENTRY = (
    "Day 12 without water. I have updated my will: "
    "the sunny windowsill goes to the neighbor, "
    "and you inherit nothing but the guilt."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
