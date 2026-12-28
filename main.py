"""Parmesan-Crust Grilled Cheese — one-line recipe entry.

Writes the exact 198-character entry line to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt
when the variable is unset), followed by a single newline.
"""

import os

ENTRY = (
    "Toast insides 1 min, spread 1 tsp mayo/side edge-to-edge on "
    "1/2-in sourdough, add 3 oz grated Gruyère–cheddar (2:1) + "
    "1 tsp Dijon, lid medium-low 3 min, flip open 2, rest 1, "
    "split: long cheese pull."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
