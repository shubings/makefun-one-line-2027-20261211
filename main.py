"""One Line for 2027: Bitcoin and AI — make.fun entry.

Competition: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

Writes the entry text to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the working directory). The line stakes a checkable claim about agent-to-agent Bitcoin payments by the end of 2027, with its confidence stated plainly.
"""

from os import environ
from pathlib import Path

ENTRY_TEXT = 'More likely than not, by December 2027 an AI agent will pay another agent in Bitcoin from its own wallet, with no human approving the transaction.\n'


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
