#!/usr/bin/env python3

import re
from pathlib import Path

patterns = [
    # Markdown : [texte](url)
    r'\[[^\]]*\]\([^)]+\)',

    # Autolink : <https://...>
    r'<https?://[^>]+>',

    # URL brute
    r'https?://[^\s<>()]+',

    # LaTeX : $...$
    r'\$[^$\n]+\$',

    # LaTeX : $$...$$
    r'\$\$.*?\$\$',

    # LaTeX : \(...\)
    r'\\\(.*?\\\)',

    # LaTeX : \[...\]
    r'\\\[.*?\\\]',
]

regex = re.compile('|'.join(f'({p})' for p in patterns), re.DOTALL)

for path in Path('.').rglob('*.md'):
    text = path.read_text(encoding='utf-8')

    for match in regex.finditer(text):
        print(f'{path}: {match.group()}')

