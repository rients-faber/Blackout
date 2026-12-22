"""Blackout, chapter 6: Day 7 and after (rooms 40-49). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 6

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(40, ""), (41, ""), (42, ""), (43, ""), (44, ""), (45, ""), (46, ""), (47, ""), (48, ""), (49, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(40, 49 + 1), None, "Day 7 and after")
