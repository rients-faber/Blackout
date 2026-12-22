#!/usr/bin/env python3
"""Look words up in the dictionary: tools/words.py ticket stamp ...
Prints each word's group and its synonyms (group 0 = ignored by the parser,
can't be used in said()). Run after ./build.sh (reads src/words.txt)."""
import os
import sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
groups = {}
for line in open(os.path.join(root, "src", "words.txt")):
    g, ws = line.split(":", 1)
    groups[int(g)] = ws.split()
for w in sys.argv[1:]:
    hit = [g for g, ws in groups.items() if w in ws]
    if hit:
        print(f"{w}: group {hit[0]}: {' '.join(groups[hit[0]])}")
    else:
        print(f"{w}: NOT in the dictionary")
