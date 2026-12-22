"""Blackout, chapter 3: Day 4 (rooms 22-27). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 3

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(22, ""), (23, ""), (24, ""), (25, ""), (26, ""), (27, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(22, 27 + 1), 28, "Day 4")
