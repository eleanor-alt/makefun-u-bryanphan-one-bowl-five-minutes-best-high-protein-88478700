#!/usr/bin/env python3
"""Write one vivid 5-minute high-protein snack bowl recipe (<=180 chars)."""
import os

ENTRY = (
    "5-min tuna crunch bowl: mash avocado, lemon, salt & chili; fold in "
    "drained tuna, cucumber & tomato; spoon over microwave rice, "
    "sriracha-mayo zigzag. Creamy-crunchy, ~35g protein!"
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, limit is 180"
    for path in ("/output/entry.txt", os.path.join("out", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {path}: {len(text)} chars")
            print(text)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./out")


if __name__ == "__main__":
    main()
