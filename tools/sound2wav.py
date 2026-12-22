"""Render an AGI PCjr SOUND resource to WAV (square waves + noise), for
previewing music without running the game.

usage: python3 sound2wav.py src/sound/1.agisound out.wav
"""
import struct
import sys
import wave

import numpy as np

RATE = 22050


def voices(data):
    offs = [struct.unpack_from("<H", data, i * 2)[0] for i in range(4)]
    for ch, off in enumerate(offs):
        notes = []
        i = off
        while i + 1 < len(data):
            dur = struct.unpack_from("<H", data, i)[0]
            if dur == 0xFFFF:
                break
            b2, b3, b4 = data[i + 2], data[i + 3], data[i + 4]
            att = b4 & 0x0F
            if ch < 3:
                div = ((b2 & 0x3F) << 4) | (b3 & 0x0F)
                notes.append((dur, 111860 / div if div else 0, att, None))
            else:
                notes.append((dur, 0, att, b3 & 0x07))
            i += 5
        yield ch, notes


def render(data):
    tracks = []
    rng = np.random.default_rng(0)
    for ch, notes in voices(data):
        out = []
        phase = 0.0
        for dur, hz, att, noise in notes:
            n = int(dur * RATE / 60)
            amp = 0 if att >= 15 else 10 ** (-2 * att / 20)
            if noise is not None:
                seg = rng.uniform(-1, 1, n) * amp * 0.5
            elif hz > 0:
                t = phase + np.arange(n) * hz / RATE
                seg = np.where((t % 1.0) < 0.5, 1.0, -1.0) * amp
                phase = (phase + n * hz / RATE) % 1.0
            else:
                seg = np.zeros(n)
            out.append(seg)
        if out:
            tracks.append(np.concatenate(out))
    length = max(len(t) for t in tracks)
    mix = np.zeros(length)
    for t in tracks:
        mix[:len(t)] += t
    mix *= 0.2
    return np.clip(mix, -1, 1)


if __name__ == "__main__":
    data = open(sys.argv[1], "rb").read()
    pcm = (render(data) * 32767).astype("<i2")
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm.tobytes())
