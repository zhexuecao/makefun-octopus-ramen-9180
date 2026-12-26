"""Copy the octopus ramen picture to the entry output.

The gate accepts a whole PNG or JPEG at /output/entry.png, so the
1024x1024 JPEG is copied there unchanged.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file() or source.stat().st_size == 0:
        raise FileNotFoundError(f"missing entry picture: {source}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
