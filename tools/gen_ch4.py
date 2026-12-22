"""Blackout, chapter 4: Day 5 (rooms 28-33). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 4

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(28, ""), (29, ""), (30, ""), (31, ""), (32, ""), (33, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(28, 33 + 1), 34, "Day 5")
