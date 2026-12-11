"""Write the 3-ingredient expensive-tasting recipe line to /output/entry.txt.

Chicken thighs, lemon, honey. The trick is the cold dry pan: the skin
renders slowly and turns glass-crisp, and the drippings become the sauce.
"""

import os

LINE = (
    "Sear chicken thighs skin-down in a cold dry pan 12 minutes until "
    "glass-crisp, then whisk lemon and honey into the drippings for a "
    "glossy lacquer."
)


def main():
    # The gate allows at most 160 characters; fail loudly rather than
    # ship an invalid line if the recipe is ever edited longer.
    assert len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
