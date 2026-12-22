"""SOUND resources: an original title theme plus sound effects.

1 title theme, 2 alarm, 3 rumble, 4 cryo hiss, 5 clunk, 6 beep,
7 party mode, 8 falling whistle, 9 parachutes popping, 10 explosion
"""

from agi import *

EIGHTH = 14  # ticks (1/60 s) per eighth note, about 128 bpm


def bars(s):
    """'A4:2 E5:2 ...' -> [(note, units), ...]"""
    out = []
    for tok in s.split():
        n, u = tok.split(":")
        out.append((n, float(u)))
    return out


MELODY = bars("""
    A4:2 E5:2 A5:3 G5:1   F5:2 E5:2 C5:4
    E5:2 G5:2 C6:3 B5:1   D6:4 B5:2 G5:2
    A5:2 C6:2 B5:2 A5:2   F5:3 G5:1 A5:4
    F5:2 A5:2 D6:2 C6:2   B5:4 G#5:4
    A5:2 C6:2 F6:3 E6:1   D6:2 B5:2 G5:4
    E5:2 G5:2 B5:2 E6:2   C6:3 B5:1 A5:4
    A5:2 F5:2 C6:2 A5:2   B5:2 G5:2 D6:2 B5:2
    E6:3 D6:1 B5:2 G#5:2  A5:8
""")

CHORDS = "Am F C G Am F Dm E F G Em Am F G E Am".split()

ARP = {
    "Am": "C4 E4 A4 E4", "F": "A3 C4 F4 C4", "C": "E4 G4 C5 G4", "G": "D4 G4 B4 G4",
    "Dm": "F4 A4 D5 A4", "E": "G#4 B4 E5 B4", "Em": "G4 B4 E5 B4",
}
ROOT = {"Am": ("A2", "A3"), "F": ("F3", "F4"), "C": ("C3", "C4"), "G": ("G3", "G4"),
        "Dm": ("D3", "D4"), "E": ("E3", "E4"), "Em": ("E3", "E4")}


def theme():
    harmony = [(n, 2) for ch in CHORDS for n in ARP[ch].split()]
    bass = [(ROOT[ch][i % 2], 1) for ch in CHORDS for i in range(8)]
    assert sum(u for _, u in MELODY) == sum(u for _, u in harmony) == sum(u for _, u in bass)
    hat = []
    for _ in range(len(CHORDS) * 4):  # soft tick on each beat
        hat += [(2, 4 | 0, 11), (EIGHTH * 2 - 2, 0, 15)]
    return build_sound([
        tone_voice(MELODY, 0, EIGHTH, vol=1),
        tone_voice(harmony, 1, EIGHTH, vol=6),
        tone_voice(bass, 2, EIGHTH, vol=3),
        noise_voice(hat),
    ])


def alarm():
    """Two-tone whoop, about 2 seconds; the room logic loops it."""
    notes = []
    for _ in range(2):
        notes += [("A5", 1), ("E5", 1)] * 3 + [("R", 1)]
    return build_sound([tone_voice(notes, 0, 9, vol=3, gap=0)])


def rumble():
    ev = [(4, 4 | 2, a) for a in (2, 0, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 12)]
    low = [("A2", 6), ("A#2", 6), ("A2", 6), ("B2", 4)]
    return build_sound([tone_voice(low, 0, 3, vol=4, gap=0), b"\xFF\xFF", b"\xFF\xFF",
                        noise_voice(ev)])


def hiss():
    ev = [(6, 4 | 0, a) for a in (1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13)]
    return build_sound([b"\xFF\xFF", b"\xFF\xFF", b"\xFF\xFF", noise_voice(ev)])


def clunk():
    ev = [(3, 4 | 1, 0), (3, 4 | 2, 4), (4, 4 | 3, 8)]
    return build_sound([tone_voice([("C3", 2), ("G2", 3)], 0, 2, vol=2, gap=0),
                        b"\xFF\xFF", b"\xFF\xFF", noise_voice(ev)])


def beep():
    return build_sound([tone_voice([("E6", 1), ("R", 1), ("B6", 2)], 0, 5, vol=3)])


def party():
    """A cheesy disco loop for the ship's PARTY MODE."""
    mel = bars("E5:1 R:1 E5:1 G5:1 A5:2 G5:1 E5:1  D5:1 R:1 D5:1 E5:1 G5:2 E5:2 "
               "E5:1 R:1 E5:1 G5:1 A5:2 C6:1 A5:1  G5:1 E5:1 D5:1 C5:1 D5:4")
    bass = bars(" ".join(["A3:1 A4:1"] * 4 + ["G3:1 G4:1"] * 4 + ["A3:1 A4:1"] * 4 + ["G3:1 G4:1"] * 4))
    hat = []
    for _ in range(16):
        hat += [(2, 4 | 0, 9), (5, 0, 15)]
    return build_sound([tone_voice(mel, 0, 7, vol=2), tone_voice(bass, 1, 7, vol=4),
                        b"\xFF\xFF", noise_voice(hat)])


def whistle():
    """Something falling a long, long way."""
    notes = [(n, 1) for n in ("C7", "B6", "A#6", "A6", "G#6", "G6", "F#6", "F6", "E6", "D#6",
                              "D6", "C#6", "C6", "B5", "A#5", "A5", "G#5", "G5", "F#5", "F5")]
    return build_sound([tone_voice(notes, 0, 4, vol=3, gap=0)])


def pop():
    """Parachutes popping open."""
    ev = [(3, 4 | 0, 0), (3, 4 | 1, 3), (6, 4 | 2, 6), (3, 4 | 0, 1), (6, 4 | 3, 8)]
    return build_sound([tone_voice([("G4", 1), ("C5", 1), ("G5", 2)], 0, 3, vol=3, gap=0),
                        b"\xFF\xFF", b"\xFF\xFF", noise_voice(ev)])


def explosion():
    """A big, rolling KA-BLAMM that slowly dies away."""
    ev = [(4, 4 | 3, 0), (6, 4 | 2, 0), (8, 4 | 3, 1)]
    ev += [(10, 4 | 3, a) for a in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14)]
    low = [("C3", 2), ("A2", 3), ("F2", 4), ("D2", 6), ("C2", 8)]
    return build_sound([tone_voice(low, 0, 6, vol=3, gap=0), b"\xFF\xFF", b"\xFF\xFF",
                        noise_voice(ev)])


def build(out_dir, preview_dir=None):
    for num, fn in ((1, theme), (2, alarm), (3, rumble), (4, hiss), (5, clunk), (6, beep),
                    (7, party), (8, whistle), (9, pop), (10, explosion)):
        open(f"{out_dir}/sound/{num}.agisound", "wb").write(fn())
