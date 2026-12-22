"""Run build() in every module under art/ to regenerate resources."""
import importlib
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(root, "tools"), os.path.join(root, "art"),
                os.path.join(root, "art", "deel1"),   # part 1's drawing, to reuse
                os.path.join(root, "art", "deel2"),   # GGW 2's drawing, to reuse
                os.path.join(root, "art", "deel3")]   # GGW 3's drawing, to reuse
os.chdir(root)

for name in sorted(os.listdir("art")):
    if name.endswith(".py") and not name.startswith("_"):
        mod = importlib.import_module(name[:-3])
        if hasattr(mod, "build"):
            mod.build("src", "preview")
