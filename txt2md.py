#!/usr/bin/env python3
# txt2md
import sys
import re
from pathlib import Path
import os

def line_to_md(line):
    line = line.strip()
    if not line:
        return ''

    # Detect encabezed simples by len & ausence of point
    if len(line) <= 60 and line.isupper() and not "." in line:
        return f'# {line.title()}'

    # Detect lists w - / * o numerated
    if re.match(r'^\s*[-*]\s+', line):
        return f'{line}'
    if re.match(r'^\s*\d+\.\s+', line):
        return f'{line}'

    # Code/monospace simple (large lines !w spaces)
    if len(line) > 10 and line.count(' ') < 2:
        return f'`{line}`'

    # <p> normal
    return line

def main():
    if len(sys.argv) < 3:
        print('Use: txt2md.py input.txt output.md')
        sys.exit(1)

    infile : Path = Path(os.getcwd()) / sys.argv[1]
    outfile : Path = Path(os.getcwd()) / sys.argv[2]

    print(infile, outfile)
    with open(infile, 'r', encoding='utf-8') as f:
        lines : list[str] = f.readlines()

    with open(outfile, 'w', encoding='utf-8') as f:
        i = 0
        while i < len(lines):
            line : str = lines[i]
            md_line : str = line_to_md(line)

            f.write(f'{md_line if md_line else ""}\n')
            i += 1

if __name__ == '__main__':
    main()