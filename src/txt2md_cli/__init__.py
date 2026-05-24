"""
txt2md-cli
==========
Convert plain text files to Markdown with automatic detection of headings,
lists, numbered lists, and inline code blocks.

Usage (CLI):
    txt2md input.txt output.md

Usage (Python):
    from txt2md_cli import convert_file, line_to_md
    convert_file("input.txt", "output.md")
"""

__version__ = "0.1.0"
__author__ = "Santt997"
__license__ = "MIT"

from txt2md_cli.cli import convert_file, line_to_md

__all__ = ["convert_file", "line_to_md", "__version__"]
