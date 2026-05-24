#!/usr/bin/env python3
"""
txt2md-cli — Convert plain text files to Markdown.

Automatic detection rules (applied in order):
  1. ALL-CAPS short lines (≤60 chars, no period) → # Heading
  2. Lines starting with - or * → bullet list item (preserved)
  3. Lines starting with digit+dot → numbered list item (preserved)
  4. Long words without spaces (len>10, spaces<2) → `inline code`
  5. Everything else → plain paragraph text

Usage:
    txt2md input.txt output.md
"""

import argparse
import os
import re
import sys
from pathlib import Path


def line_to_md(line: str) -> str:
    """
    Convert a single plain-text line to its Markdown equivalent.

    Args:
        line: A raw line of text (may include trailing newline).

    Returns:
        The Markdown-formatted string (without trailing newline).
        Returns an empty string for blank lines.
    """
    line = line.strip()
    if not line:
        return ""

    # ALL-CAPS short line without a period → Heading
    if len(line) <= 60 and line.isupper() and "." not in line:
        return f"# {line.title()}"

    # Bullet list items (- or *)
    if re.match(r"^\s*[-*]\s+", line):
        return line

    # Numbered list items (1. 2. etc.)
    if re.match(r"^\s*\d+\.\s+", line):
        return line

    # Long token with almost no spaces → inline code
    if len(line) > 10 and line.count(" ") < 2:
        return f"`{line}`"

    # Plain paragraph
    return line


def convert_file(input_path: str | Path, output_path: str | Path) -> int:
    """
    Convert a plain text file to Markdown, writing the result to *output_path*.

    Args:
        input_path:  Path to the source `.txt` file.
        output_path: Path to write the resulting `.md` file.

    Returns:
        Number of lines written.

    Raises:
        SystemExit: If the input file does not exist.
    """
    input_path = Path(input_path)
    output_path = Path(output_path)

    if not input_path.exists():
        print(f"Error: input file not found: '{input_path}'", file=sys.stderr)
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    output_path.parent.mkdir(parents=True, exist_ok=True)

    written = 0
    with open(output_path, "w", encoding="utf-8") as f:
        for line in lines:
            md_line = line_to_md(line)
            f.write(f"{md_line}\n")
            written += 1

    print(f"✅ Converted {written} lines: '{input_path}' → '{output_path}'")
    return written


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="txt2md",
        description="Convert plain text files to Markdown with automatic formatting detection.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  txt2md notes.txt notes.md
  txt2md README.txt README.md
  txt2md /path/to/file.txt /path/to/output.md
        """,
    )
    parser.add_argument(
        "input",
        metavar="INPUT",
        help="Path to the source .txt file",
    )
    parser.add_argument(
        "output",
        metavar="OUTPUT",
        help="Path to write the resulting .md file",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )

    args = parser.parse_args()

    # Resolve paths relative to cwd (matching original script behaviour)
    infile = Path(os.getcwd()) / args.input
    outfile = Path(os.getcwd()) / args.output

    convert_file(infile, outfile)


if __name__ == "__main__":
    main()
