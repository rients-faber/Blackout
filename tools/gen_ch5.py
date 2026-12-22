"""Blackout, chapter 5: Day 6 (rooms 34-39). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 5

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(34, ""), (35, ""), (36, ""), (37, ""), (38, ""), (39, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(34, 39 + 1), 40, "Day 6")
