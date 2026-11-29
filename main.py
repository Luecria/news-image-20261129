#!/usr/bin/env python3
"""Place the bundled newspaper image at the program/v1 output location."""

from pathlib import Path
from shutil import copyfile


def main():
    image = Path(__file__).resolve().with_name("entry.png")
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    copyfile(image, target)


if __name__ == "__main__":
    main()
