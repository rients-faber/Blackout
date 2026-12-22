"""Blackout, chapter 1: Day 2 (rooms 7-13). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 1

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(7, ""), (8, ""), (9, ""), (10, ""), (11, ""), (12, ""), (13, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(7, 13 + 1), 14, "Day 2")
