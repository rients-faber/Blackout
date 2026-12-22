"""Blackout, chapter 0: Prologue and day 1 (rooms 1-6). PLACEHOLDER: the real chapter
replaces this file.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403

CH = 0

DEFINES = """"""

WORDS = {}

ITEMS = []

DEATHS = []

STOPS = [(2, ""), (3, ""), (4, ""), (5, ""), (6, "")]

DONE = ""


def logics():
    return stub_logics(CH, range(1, 6 + 1), 7, "Prologue and day 1")
