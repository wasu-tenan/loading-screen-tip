#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life.

The joke is built like a game trade-off: a tiny, exact time saving is
bought with a wildly disproportionate physical cost. Six bags, the
third floor, one trip and forty seconds make the bad decision feel
measurable, while both wrists being spent until Thursday lands the
adult-life punchline.
"""

import argparse
import os
from pathlib import Path


TIP = (
    "Tip: Carrying all 6 grocery bags to the third floor in one trip "
    "saves 40 seconds and spends both wrists until Thursday."
)


def resolve_output_dir(cli_value):
    """Pick the output directory: CLI flag, then env var, then /output."""
    if cli_value:
        return Path(cli_value)
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return Path(env_value)
    return Path("/output")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None, help="Output directory")
    args = parser.parse_args()

    output_dir = resolve_output_dir(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # One sentence, no trailing newline, identical on every run.
    (output_dir / "entry.txt").write_text(TIP, encoding="utf-8")


if __name__ == "__main__":
    main()
