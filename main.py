"""One sentence from a houseplant that did not survive the holiday."""

import os

LINE = (
    "While you were away, your brother watered the fake fern every "
    "morning and kept apologizing to me, so I died as the only "
    "honest plant in the house."
)


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "output/entry.txt"])

    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
