"""Cat hotel review: one line, no mercy."""

import os

REVIEW = (
    "Zero stars. The 'suite' was a cardboard box, room service brought "
    "food I could have caught myself, and the staff watched me sleep."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # the review is the whole entry: rating, room, service, staff
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
