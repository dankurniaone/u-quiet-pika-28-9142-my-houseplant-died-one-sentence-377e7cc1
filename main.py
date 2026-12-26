"""Houseplant excuse entry for the make.fun bounty.

Writes one sentence to the output folder the judge reads.
"""

import os
from pathlib import Path

TEXT = (
    "Brother, you watered the fake fern every day and called it "
    "thriving while I dried out beside it, so I died politely "
    "rather than embarrass either of us."
)


def output_folders():
    folders = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        folders.append(Path(env_dir))
    folders.append(Path("/output"))
    folders.append(Path("output"))
    return folders


def main():
    if not 1 <= len(TEXT) <= 200:
        raise SystemExit("entry text outside the 1 to 200 character gate")
    written = 0
    for folder in output_folders():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("no output folder was writable")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
