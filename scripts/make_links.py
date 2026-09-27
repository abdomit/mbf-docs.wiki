#!/usr/bin/env python3

import glob

flist = glob.glob('*.md')
flist.sort()

for fname in flist:
    str_a = fname[:-3]
    str_b = str_a.replace('-', ' ')
    print(f"[{str_b}]({str_a})")
