"""make.fun entry: A Dog's One-Line Yelp Review.

One short, funny Yelp review, written by a dog, about an everyday place:
the vet. The review is fair - one star for the thermometer, an honest
admission that the biscuits by the scale will bring him back. They always do.
"""

import os

LINE = (
    "One star for the vet: promised treats, received thermometer. The "
    "betrayal was clinical - but they keep the good biscuits by the scale, "
    "so, fine, I will be back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
