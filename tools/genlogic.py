"""Copy scripts/*.agilogic to src/logic, joining adjacent string literals.

agikit keeps only the first of several adjacent literals ("a" "b"), so long
messages written over several lines are merged here before compiling.
"""
import os
import re
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, dst = os.path.join(root, "scripts"), os.path.join(root, "src", "logic")
os.makedirs(dst, exist_ok=True)
for f in os.listdir(dst):
    if f.endswith(".agilogic"):
        os.remove(os.path.join(dst, f))


for name in sorted(os.listdir(src)):
    if not name.endswith(".agilogic"):
        continue
    text = open(os.path.join(src, name)).read()
    # repeatedly merge `"...."<newline + indent>"...."` into one literal
    out, n = re.subn(r'"[ \t]*\n[ \t]*"', "", text)
    open(os.path.join(dst, name), "w").write(out)
