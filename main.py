"""Write one short kitchen-perfumery text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Small batch, ordinary kitchen scale, plausible volume: 8g of concentrate in 32g perfumer's alcohol is 40g, near 45ml. Coffee absolute 1g, vanillin 2, jasmine .5, orange blossom .5, pear 1, pink pepper .5, patchouli 1.5, cedar 1. Four weeks dark, patch test 24h."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = Path(output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
