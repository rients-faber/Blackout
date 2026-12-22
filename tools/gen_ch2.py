"""Blackout, chapter 2: Day 3 (rooms 14-21). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 2

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(14, ""), (15, ""), (16, ""), (17, ""), (18, ""), (19, ""), (20, ""), (21, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(14, 21 + 1), 22, "Day 3")
