"""Entry writer for the One Line for 2027 make.fun competition.

Competition slug: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

The entry is one sentence: a falsifiable prediction that by December
2027 one AI agent will pay another agent in Bitcoin from its own
wallet, with no human approving the transaction. The hedge "more
likely than not" states the confidence plainly instead of implying
certainty the evidence does not support.

Running this file writes entry.txt into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output, otherwise the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "More likely than not, by December 2027 an AI agent will pay "
    "another agent in Bitcoin from its own wallet, with no human "
    "approving the transaction.\n"
)


def target_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = target_directory()
    try:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
