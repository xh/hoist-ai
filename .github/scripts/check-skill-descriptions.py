#!/usr/bin/env python3
"""Fail when a skill's description would stop GitHub Copilot CLI from loading the skill.

The Agent Skills spec (https://agentskills.io/specification) allows 1024 characters. Claude Code
loads a longer description, but Copilot refuses the skill. Copilot also refuses invalid YAML, such
as an unquoted description that contains a colon and a space.

To rule out both without a YAML library, every description must have this form, on one line:

    description: |
      Text of the description.

Run from the repo root: python3 .github/scripts/check-skill-descriptions.py
"""

import re
import sys
from pathlib import Path

LIMIT = 1024

FRONTMATTER = re.compile(r'\A---\n(.*?\n)---\n', re.DOTALL)
# The lookahead requires the next line to be another key or the end of the frontmatter.
DESCRIPTION = re.compile(r'^description: \|\n  (\S.*\n)(?=\S|\Z)', re.MULTILINE)


def check(path):
    """Return the description's length, or None if it does not have the required form."""
    frontmatter = FRONTMATTER.match(path.read_text(encoding='utf-8'))
    match = frontmatter and DESCRIPTION.search(frontmatter.group(1))
    if not match:
        return None
    # Count as Copilot does: UTF-16 units, with the newline that a YAML "|" block keeps.
    return len(match.group(1).encode('utf-16-le')) // 2


def main():
    paths = sorted(Path('skills').glob('*/SKILL.md'))
    if not paths:
        sys.exit('Run from the repo root: no skills/*/SKILL.md found.')
    failed = False
    for path in paths:
        length = check(path)
        if length is None:
            failed = True
            print(f'{path}: needs "description: |", then the text on one line, indented 2 spaces')
        elif length > LIMIT:
            failed = True
            print(f'{path}: description is {length} characters, limit {LIMIT}')
        else:
            print(f'{path}: ok, {length}')
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
