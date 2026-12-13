# SPDX-License-Identifier: MIT

import os
from pathlib import Path


REVIEW = "Being human: waterproof skin, but one wet sock has me browsing other species—1/5 stars."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((REVIEW + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
