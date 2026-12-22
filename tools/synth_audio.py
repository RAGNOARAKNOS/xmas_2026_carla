"""Music and sound effects for "Merry CBear Christmas 2026".

usage: python -P synth_audio.py OUT_DIR
Writes mono 16-bit WAVs at 32 kHz: five seamless music loops (public-domain
carols plus one original tune) and twelve sound effects.
"""
import os
import sys
import wave

import numpy as np

SR = 32000
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(2026)

# ---------------------------------------------------------------- notes ----
IDX = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5,
       'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}


def midi(n):
    return 12 * (int(n[-1]) + 1) + IDX[n[:-1]]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


CH = {'G': ['G', 'B', 'D'], 'C': ['C', 'E', 'G'], 'D': ['D', 'F#', 'A'],
      'D7': ['D', 'F#', 'A', 'C'], 'A7': ['A', 'C#', 'E', 'G'], 'A': ['A', 'C#', 'E'],
      'B7': ['B', 'D#', 'F#', 'A'], 'B': ['B', 'D#', 'F#'], 'Em': ['E', 'G', 'B'],
      'Am': ['A', 'C', 'E']}

# ---------------------------------------------------------- instruments ----
NYQ = 0.45 * SR


def tvec(seconds):
    return np.arange(int(SR * seconds)) / SR


def adsr(t, dur, a=0.01, d=0.08, s=0.8, r=0.1):
    env = np.ones_like(t)
    env = np.where(t < a, t / a, env)
    dec = (t >= a) & (t < a + d)
    env = np.where(dec, 1 - (1 - s) * (t - a) / d, env)
    env = np.where((t >= a + d) & (t < dur), s, env)
    rel = t >= dur
    env = np.where(rel, s * np.exp(-(t - dur) / (r / 3)), env)
    return env


def fade_in(y, ms=1.5):
    n = max(1, int(SR * ms / 1000))
    y[:n] *= np.linspace(0, 1, n)
    return y


def partials(f, t, spec):
    y = np.zeros_like(t)
    for ratio, amp, tau in spec:
        if ratio * f < NYQ:
            y += amp * np.sin(2 * np.pi * ratio * f * t) * np.exp(-t / tau)
    return y


def musicbox(f, dur, v=1.0):
    t = tvec(2.2)
    tau = 1.0 * (523 / f) ** 0.35
    y = partials(f, t, [(1, 1.0, tau), (2, 0.10, tau * 0.35), (6.27, 0.05, 0.06)])
    n = int(0.002 * SR)
    y[:n] += rng.standard_normal(n) * 0.04 * np.linspace(1, 0, n)
    return v * fade_in(y, 1)


def glock(f, dur, v=1.0):
    t = tvec(2.0)
    y = partials(f, t, [(1, 1.0, 1.3), (2.76, 0.30, 0.35), (5.40, 0.12, 0.12), (8.93, 0.05, 0.06)])
    return v * fade_in(y, 0.8) / 1.2


def pluck(f, dur, v=1.0, tau=0.35, bright=1.0, gate=True):
    t = tvec(dur + 1.2)
    y = np.zeros_like(t)
    for k in range(1, 9):
        if k * f >= NYQ:
            break
        y += (1 / k ** 1.3) * np.sin(2 * np.pi * k * f * t + 0.2 * k) * np.exp(-t * (1 / tau + 2.5 * k * bright))
    if gate:
        y *= np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.03))
    return v * fade_in(y, 2) / 1.6


def harp(f, dur, v=1.0):
    return pluck(f, 3.0, v, tau=1.3, bright=0.35, gate=False)


def reed(f, dur, v=1.0):
    t = tvec(dur + 0.35)
    y = np.zeros_like(t)
    for det in (-0.0017, 0.0017):
        ff = f * (1 + det)
        for k in range(1, 12):
            if k * ff >= NYQ:
                break
            y += (1 / k) * (1.0 if k % 2 else 0.6) * np.exp(-k / 9) * np.sin(2 * np.pi * k * ff * t + 0.3 * k)
    y *= 1 + 0.07 * np.sin(2 * np.pi * 5.2 * t)
    return v * y * adsr(t, dur, a=0.035, d=0.08, s=0.8, r=0.12) / 3


def tuba(f, dur, v=1.0):
    t = tvec(dur + 0.3)
    ph = 2 * np.pi * np.cumsum(f * (1 - 0.03 * np.exp(-t / 0.03))) / SR
    y = sum(a * np.sin(k * ph) for k, a in enumerate([1, .55, .3, .15, .08, .04], 1))
    return v * y * adsr(t, dur, a=0.03, d=0.1, s=0.7, r=0.08) / 1.8


def brass(f, dur, v=1.0):
    t = tvec(dur + 0.45)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.clip((t - 0.15) / 0.2, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    bright = np.clip(t / 0.06, 0, 1)
    y = np.zeros_like(t)
    for k in range(1, 14):
        if k * f >= NYQ:
            break
        y += (1 / k) * np.sin(k * ph) * bright ** (k / 3)
    return v * y * adsr(t, dur, a=0.03, d=0.1, s=0.85, r=0.15) / 2.5


def bellshake(v=1.0):
    t = tvec(0.25)
    y = np.zeros_like(t)
    for _ in range(7):
        f = rng.uniform(2600, 8500)
        y += rng.uniform(0.3, 1) * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / rng.uniform(0.02, 0.09))
    n = np.diff(rng.standard_normal(len(t)) * np.exp(-t / 0.012), prepend=0)
    return v * (y + 0.4 * n) / 4


def woodblock(v=1.0, f=1150):
    t = tvec(0.12)
    y = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.025) + 0.4 * np.sin(2 * np.pi * 2.6 * f * t) * np.exp(-t / 0.012)
    y += 0.3 * rng.standard_normal(len(t)) * np.exp(-t / 0.003)
    return v * y / 1.5


# --------------------------------------------------------------- mixing ----
class Track:
    def __init__(self, beats, bpm, tail=3.5):
        self.beat = 60.0 / bpm
        self.length = int(round(beats * self.beat * SR))
        self.buf = np.zeros(self.length + int(tail * SR))

    def add(self, sig, at):
        i = max(0, int(round(at * SR)))
        j = min(len(self.buf), i + len(sig))
        self.buf[i:j] += sig[: j - i]


def comb(x, d, g):
    y = x.copy()
    for s in range(d, len(y), d):
        e = min(s + d, len(y))
        y[s:e] += g * y[s - d:e - d]
    return y


def allpass(x, d, g):
    y = np.zeros_like(x)
    y[:d] = -g * x[:d]
    for s in range(d, len(y), d):
        e = min(s + d, len(y))
        y[s:e] = -g * x[s:e] + x[s - d:e - d] + g * y[s - d:e - d]
    return y


def reverb(x, wet=0.18, size=1.0):
    ds = [int(SR * ms * size / 1000) for ms in (29.7, 37.1, 41.1, 43.7)]
    w = sum(comb(x, d, 0.77) for d in ds) / 4
    w = allpass(allpass(w, int(SR * 0.005), 0.7), int(SR * 0.0017), 0.7)
    return (1 - wet) * x + wet * w


def master(y, rms_target=None, peak=0.6):
    rms = np.sqrt(np.mean(y ** 2)) + 1e-9
    g = peak / (np.max(np.abs(y)) + 1e-9)
    if rms_target:
        g = min(g, rms_target / rms)
    y = y * g
    return np.tanh(y * 1.1) / np.tanh(1.1)


def write(name, y):
    path = os.path.join(OUT, name)
    data = (np.clip(y, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print(f"{name:24s} {len(y) / SR:6.2f}s peak {np.max(np.abs(y)):.2f} rms {np.sqrt(np.mean(y ** 2)):.3f}")


def finish_loop(tr, wet, size=1.0, rms=0.085):
    y = reverb(tr.buf, wet, size)
    L = tr.length
    out = y[:L].copy()
    tail = y[L:]
    out[:len(tail)] += tail[:L]          # wrap the ringing tail onto the start: seamless loop
    return master(out, rms_target=rms, peak=0.62)


# --------------------------------------------------------------- scores ----
def seq(tr, notes, inst, start, transpose=0, v=1.0, gate=0.9):
    b = start
    for p, d in notes:
        if p != 'R':
            for q in (p if isinstance(p, (list, tuple)) else [p]):
                tr.add(inst(hz(midi(q) + transpose), d * tr.beat * gate, v), b * tr.beat)
        b += d
    return b


def beats(notes):
    return sum(d for _, d in notes)


def bars_of(chords):
    """chords: list of bars; a bar is a name (whole bar) or a list of (name, beats)."""
    return chords


def each_chord(chords, meter):
    b = 0
    for bar in chords:
        segs = [(bar, meter)] if isinstance(bar, str) else bar
        assert abs(sum(s for _, s in segs) - meter) < 1e-9, bar
        for name, n in segs:
            yield b, name, n
            b += n


def note(name, octave):
    return f"{name}{octave}"


# 1. Title: "We Wish You a Merry Christmas" - music box waltz, G major, 3/4
WW = [('G4', 1), ('G4', .5), ('A4', .5), ('G4', .5), ('F#4', .5),
      ('E4', 1), ('E4', 1), ('E4', 1),
      ('A4', 1), ('A4', .5), ('B4', .5), ('A4', .5), ('G4', .5),
      ('F#4', 1), ('D4', 1), ('D4', 1),
      ('B4', 1), ('B4', .5), ('C5', .5), ('B4', .5), ('A4', .5),
      ('G4', 1), ('E4', 1), ('D4', .5), ('D4', .5),
      ('E4', 1), ('A4', 1), ('F#4', 1),
      ('G4', 2), ('D4', 1)]
WW_CH = ['G', 'C', 'A7', 'D', 'B7', 'Em', [('C', 1), ('D7', 2)], 'G']
assert beats(WW) == 24


def title():
    tr = Track(48, 104)
    for p in range(2):
        s = p * 24
        seq(tr, WW, musicbox, s, 12, 0.9)
        if p == 1:
            seq(tr, WW, glock, s, 24, 0.22)
        for b, name, n in each_chord(WW_CH, 3):
            cn = CH[name]
            for k in range(int(n)):
                bb = s + b + k
                if (b + k) % 3 == 0:
                    tr.add(musicbox(hz(midi(note(cn[0], 3))), 1, 0.55), bb * tr.beat)
                else:
                    for q in cn[:3]:
                        tr.add(musicbox(hz(midi(note(q, 4))), 1, 0.16), bb * tr.beat)
    return finish_loop(tr, 0.24, 1.2, rms=0.075)


# 2. Town: "Jingle Bells" (chorus) - bells and pizzicato, G major, 4/4
JB = [('B4', 1), ('B4', 1), ('B4', 2),
      ('B4', 1), ('B4', 1), ('B4', 2),
      ('B4', 1), ('D5', 1), ('G4', 1.5), ('A4', .5),
      ('B4', 4),
      ('C5', 1), ('C5', 1), ('C5', 1.5), ('C5', .5),
      ('C5', 1), ('B4', 1), ('B4', 1), ('B4', .5), ('B4', .5),
      ('B4', 1), ('A4', 1), ('A4', 1), ('B4', 1),
      ('A4', 2), ('D5', 2),
      ('B4', 1), ('B4', 1), ('B4', 2),
      ('B4', 1), ('B4', 1), ('B4', 2),
      ('B4', 1), ('D5', 1), ('G4', 1.5), ('A4', .5),
      ('B4', 4),
      ('C5', 1), ('C5', 1), ('C5', 1.5), ('C5', .5),
      ('C5', 1), ('B4', 1), ('B4', 1), ('B4', .5), ('B4', .5),
      ('D5', 1), ('D5', 1), ('C5', 1), ('A4', 1),
      ('G4', 4)]
JB_CH = ['G', 'G', 'G', 'G', 'C', 'G', 'A7', 'D7', 'G', 'G', 'G', 'G', 'C', 'G', 'D7', 'G']
assert beats(JB) == 64


def bounce_accomp(tr, chords, start, meter=4, bass_oct=2, v_bass=0.8, v_ch=0.22):
    for b, name, n in each_chord(chords, meter):
        cn = CH[name]
        for k in range(int(n)):
            pos = (b + k) % meter
            bb = start + b + k
            if pos in (0, 2):
                q = cn[0] if pos == 0 or n < 4 and k == 0 else cn[2]
                tr.add(pluck(hz(midi(note(q, bass_oct))), 0.45 * tr.beat, v_bass, tau=0.4), bb * tr.beat)
            else:
                for q in cn[:3]:
                    tr.add(pluck(hz(midi(note(q, 4))), 0.3 * tr.beat, v_ch, tau=0.25, bright=0.6), bb * tr.beat)


def bells(tr, total_beats, v=0.16):
    for i in range(int(total_beats * 2)):
        acc = 1.0 if i % 2 == 0 else 0.6
        tr.add(bellshake(v * acc), (i * 0.5 + rng.uniform(-0.01, 0.01)) * tr.beat)


def town():
    tr = Track(128, 150)
    for p in range(2):
        s = p * 64
        if p == 0:
            seq(tr, JB, glock, s, 12, 0.75)
        else:
            seq(tr, JB, musicbox, s, 12, 0.85)
            seq(tr, JB, glock, s, 24, 0.18)
        bounce_accomp(tr, JB_CH, s)
    bells(tr, 128, 0.13)
    return finish_loop(tr, 0.16, 1.0, rms=0.085)


# 3. Barn: "God Rest Ye Merry Gentlemen" (first phrase) - squeezebox and tuba, E minor
GR = [('E4', 1), ('B4', 1), ('B4', 1), ('A4', 1),
      ('G4', 1), ('F#4', 1), ('E4', 1), ('D4', 1),
      ('E4', 1), ('F#4', 1), ('G4', 1), ('A4', 1),
      ('B4', 3), ('E4', 1)]
GR_CH = ['Em', [('Em', 3), ('D', 1)], [('Am', 2), ('D', 2)], 'B7']
HARM = {'E4': 'C4', 'B4': 'G4', 'A4': 'F#4', 'G4': 'E4', 'F#4': 'D4', 'D4': 'B3'}
assert beats(GR) == 16


def barn():
    tr = Track(64, 100)
    for p in range(4):
        s = p * 16
        if p == 2:
            seq(tr, GR, tuba, s, -12, 0.75, gate=0.85)           # the grumpy tuba verse
        else:
            seq(tr, GR, reed, s, 0, 0.7, gate=0.92)
        if p in (1, 3):
            seq(tr, [(HARM[n], d) for n, d in GR], reed, s, 0, 0.35, gate=0.92)
        for b, name, n in each_chord(GR_CH, 4):
            cn = CH[name]
            for k in range(int(n)):
                pos = (b + k) % 4
                bb = s + b + k
                if pos == 0 or (k == 0 and n < 4):
                    tr.add(tuba(hz(midi(note(cn[0], 2))), 0.55 * tr.beat, 0.85), bb * tr.beat)
                elif pos == 2:
                    tr.add(tuba(hz(midi(note(cn[2], 2))), 0.55 * tr.beat, 0.7), bb * tr.beat)
                else:
                    for q in cn[:3]:
                        tr.add(reed(hz(midi(note(q, 3))), 0.35 * tr.beat, 0.2), bb * tr.beat)
    return finish_loop(tr, 0.12, 0.8, rms=0.085)


# 4. Mouse: an original tiptoe tune - music box, pizzicato and woodblock, E minor
MT = [('E5', .5), ('R', .5), ('G5', .5), ('R', .5), ('B5', .5), ('R', .5), ('A#5', .5), ('R', .5),
      ('A5', .5), ('G5', .5), ('F#5', .5), ('G5', .5), ('E5', 1), ('R', 1),
      ('E5', .5), ('R', .5), ('G5', .5), ('R', .5), ('B5', .5), ('R', .5), ('C6', .5), ('R', .5),
      ('B5', .5), ('A5', .5), ('G5', .5), ('F#5', .5), ('G5', .5), ('A5', .5), ('B5', 1),
      ('C6', .5), ('R', .5), ('B5', .5), ('R', .5), ('A5', .5), ('R', .5), ('G5', .5), ('R', .5),
      ('F#5', .5), ('G5', .5), ('A5', .5), ('F#5', .5), ('D#5', 1), ('R', 1),
      ('E5', .5), ('R', .5), ('B4', .5), ('R', .5), ('C5', .5), ('B4', .5), ('A4', .5), ('B4', .5),
      ('E5', 1), ('R', 1), ('R', 1), ('R', .5), ('E6', .5)]
MT_CH = ['Em', [('Am', 2), ('Em', 2)], [('Em', 2), ('C', 2)], [('G', 2), ('Em', 2)],
         'Am', 'B7', [('Em', 2), ('Am', 2)], [('Em', 3), ('B7', 1)]]
assert beats(MT) == 32


def mouse():
    tr = Track(64, 116)
    for p in range(2):
        s = p * 32
        if p == 0:
            seq(tr, MT, musicbox, s, 0, 0.85, gate=0.5)
        else:
            seq(tr, MT, glock, s, 0, 0.6, gate=0.5)
            seq(tr, MT, musicbox, s, -12, 0.35, gate=0.5)
        for b, name, n in each_chord(MT_CH, 4):
            cn = CH[name]
            for k in range(int(n)):
                bb = s + b + k
                q = cn[0] if (b + k) % 2 == 0 else cn[2]
                tr.add(pluck(hz(midi(note(q, 3))), 0.3 * tr.beat, 0.6, tau=0.15), bb * tr.beat)
                if (b + k) % 2 == 1:
                    tr.add(woodblock(0.14, 1150 if (b + k) % 4 == 1 else 950), bb * tr.beat)
    return finish_loop(tr, 0.15, 1.0, rms=0.07)


# 5. Festival: "Deck the Halls" - music box, then a little brass band, G major
DH_L1 = [('D5', 1.5), ('C5', .5), ('B4', 1), ('A4', 1),
         ('G4', 1), ('A4', 1), ('B4', 1), ('G4', 1),
         ('A4', .5), ('B4', .5), ('C5', .5), ('A4', .5), ('B4', 1.5), ('A4', .5),
         ('G4', 1), ('F#4', 1), ('G4', 2)]
DH_L3 = [('A4', 1.5), ('B4', .5), ('C5', 1), ('A4', 1),
         ('B4', 1.5), ('C5', .5), ('D5', 1), ('A4', 1),
         ('B4', .5), ('C#5', .5), ('D5', 1), ('E5', .5), ('F#5', .5), ('G5', 1),
         ('F#5', 1), ('E5', 1), ('D5', 2)]
DH_L4 = [('D5', 1.5), ('C5', .5), ('B4', 1), ('A4', 1),
         ('G4', 1), ('A4', 1), ('B4', 1), ('G4', 1),
         ('E5', .5), ('E5', .5), ('E5', .5), ('E5', .5), ('D5', 1.5), ('C5', .5),
         ('B4', 1), ('A4', 1), ('G4', 2)]
DH = DH_L1 + DH_L1 + DH_L3 + DH_L4
L1_CH = ['G', 'G', 'D7', [('G', 1), ('D', 1), ('G', 2)]]
DH_CH = L1_CH + L1_CH + ['D7', [('G', 2), ('D', 2)], 'A7', 'D'] + \
    ['G', 'G', [('C', 2), ('D7', 2)], [('G', 1), ('D7', 1), ('G', 2)]]
assert beats(DH) == 64


def festival():
    tr = Track(128, 132)
    for p in range(2):
        s = p * 64
        if p == 0:
            seq(tr, DH, musicbox, s, 12, 0.85)
            seq(tr, DH, glock, s, 12, 0.25)
        else:
            seq(tr, DH, brass, s, 0, 0.55, gate=0.85)
            seq(tr, DH, glock, s, 12, 0.3)
        bounce_accomp(tr, DH_CH, s)
    bells(tr, 128, 0.14)
    return finish_loop(tr, 0.18, 1.1, rms=0.09)


# ------------------------------------------------------------------ sfx ----
def sfx_buf(seconds):
    return np.zeros(int(SR * seconds))


def put(buf, sig, at, v=1.0):
    i = max(0, int(at * SR))
    j = min(len(buf), i + len(sig))
    buf[i:j] += v * sig[: j - i]


def sfx_master(y, wet=0.0, peak=0.75):
    if wet:
        y = reverb(np.concatenate([y, np.zeros(int(SR * 0.6))]), wet, 0.9)
    n = int(0.02 * SR)
    y[-n:] *= np.linspace(1, 0, n)
    return master(y, peak=peak)


def sleighbells():
    y = sfx_buf(1.8)
    for i in range(12):
        acc = [1, .6, .8, .6][i % 4] * (1 if i < 9 else 0.6 ** (i - 8))
        put(y, bellshake(1.0), i * 0.11 + rng.uniform(-0.008, 0.008), acc)
    return sfx_master(y, 0.1)


def knock():
    y = sfx_buf(0.8)
    for at, v in ((0.0, 0.75), (0.22, 0.6), (0.44, 0.7)):
        t = tvec(0.25)
        ph = 2 * np.pi * np.cumsum(120 * (1 + 0.6 * np.exp(-t / 0.01))) / SR
        s = np.sin(ph) * np.exp(-t / 0.06) + 0.5 * np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.03)
        s += 0.35 * np.convolve(rng.standard_normal(len(t)), np.ones(8) / 8, 'same') * np.exp(-t / 0.006)
        put(y, s, at, v)
    return sfx_master(y)


def squeak():
    y = sfx_buf(0.55)
    for at, (f0, f1, f2) in ((0.0, (2300, 3500, 2900)), (0.2, (2500, 3800, 3100))):
        dur = 0.13
        t = tvec(dur)
        x = t / dur
        f = (f0 * (1 - x) + f2 * x + (f1 - (f0 + f2) / 2) * np.sin(np.pi * x)) * (1 + 0.02 * np.sin(2 * np.pi * 35 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + 0.15 * np.sin(2 * ph)) * np.sin(np.pi * x) ** 0.6
        put(y, s, at)
    return sfx_master(y, 0.08, peak=0.5)


def glassy(f, v=1.0):
    t = tvec(0.6)
    return v * partials(f, t, [(1, 1.0, 0.25), (2.76, 0.3, 0.08), (5.4, 0.1, 0.04)])


def bauble():
    y = sfx_buf(1.7)
    t = tvec(0.6)
    f = 280 * (1 + 0.35 * np.sin(2 * np.pi * 11 * t) * np.exp(-t / 0.25))
    ph = 2 * np.pi * np.cumsum(f) / SR
    put(y, (np.sin(ph) + 0.2 * np.sin(2 * ph)) * np.exp(-t / 0.3), 0.0, 0.8)   # boing off the nose
    for at, v in ((0.0, 0.9), (0.32, 0.8), (0.56, 0.6), (0.74, 0.45), (0.86, 0.35), (0.94, 0.25), (0.99, 0.18)):
        put(y, glassy(rng.choice([1760, 2093, 2349, 2637])), at, v)
    for i in range(24):                                                       # rolling away
        put(y, glassy(rng.uniform(2400, 3200), 0.08 * (1 - i / 24)), 1.04 + i * 0.025)
    return sfx_master(y, 0.12)


def sparkle():
    y = sfx_buf(1.5)
    for i, n in enumerate(['G5', 'B5', 'D6', 'G6', 'B6', 'D7']):
        put(y, musicbox(hz(midi(n)), 0.3), i * 0.06, 0.7)
    for _ in range(26):
        at = rng.uniform(0, 1.0)
        put(y, glock(rng.uniform(3000, 6500), 0.1), at, rng.uniform(0.05, 0.18) * (1.1 - at))
    return sfx_master(y, 0.18)


def twinkle():
    y = sfx_buf(1.0)
    for i, n in enumerate(['E6', 'G6', 'C7']):
        put(y, glock(hz(midi(n)), 0.2), i * 0.09, 0.8)
    for _ in range(8):
        put(y, glock(rng.uniform(3500, 6500), 0.1), rng.uniform(0.1, 0.5), 0.08)
    return sfx_master(y, 0.18, peak=0.6)


def tada():
    y = sfx_buf(1.4)
    for n in ('G4', 'B4', 'D5'):
        put(y, brass(hz(midi(n)), 0.11), 0.0, 0.7)
    for n in ('C5', 'E5', 'G5', 'C6'):
        put(y, brass(hz(midi(n)), 0.85), 0.16, 0.6)
    put(y, glock(hz(midi('C7')), 0.3), 0.16, 0.3)
    return sfx_master(y, 0.15)


def fanfare():
    y = sfx_buf(1.8)
    for i, n in enumerate(('G4', 'C5', 'E5')):
        put(y, brass(hz(midi(n)), 0.1), i * 0.13, 0.75)
    put(y, brass(hz(midi('G5')), 0.75), 0.39, 0.8)
    for n in ('C5', 'E5'):
        put(y, brass(hz(midi(n)), 0.75), 0.39, 0.45)
    return sfx_master(y, 0.15)


def clack():
    y = sfx_buf(0.3)
    put(y, woodblock(1.0, 900), 0.0)
    put(y, woodblock(0.6, 760), 0.07)
    return sfx_master(y, peak=0.6)


def bloop():
    y = sfx_buf(0.5)
    for at, f0, f1, d, v in ((0.0, 260, 900, 0.09, 1.0), (0.18, 700, 1400, 0.05, 0.45)):
        t = tvec(d * 2.2)
        f = f0 * (f1 / f0) ** np.clip(t / d, 0, 1)
        ph = 2 * np.pi * np.cumsum(f) / SR
        put(y, np.sin(ph) * np.sin(np.pi * np.clip(t / (d * 2.2), 0, 1)) ** 0.7, at, v)
    return sfx_master(y, 0.1, peak=0.65)


def harp_gliss():
    y = sfx_buf(2.6)
    for i, n in enumerate(['C4', 'E4', 'G4', 'B4', 'D5', 'E5', 'G5', 'B5', 'C6']):
        put(y, harp(hz(midi(n)), 2.0), i * 0.05, 0.45 + 0.04 * i)
    return sfx_master(y, 0.2, peak=0.65)


def unwrap():
    y = sfx_buf(1.4)
    for _ in range(34):
        at = rng.uniform(0, 0.9)
        d = rng.uniform(0.01, 0.05)
        t = tvec(d)
        n = rng.standard_normal(len(t))
        n = 0.6 * np.diff(n, prepend=0) + 0.4 * n
        put(y, n * np.sin(np.pi * t / d), at, rng.uniform(0.15, 0.6))
    put(y, glock(hz(midi('G6')), 0.2), 0.95, 0.35)
    put(y, glock(hz(midi('C7')), 0.2), 1.05, 0.35)
    return sfx_master(y, 0.08, peak=0.6)


# ---------------------------------------------------------------- write ----
for name, fn in [('music_title.wav', title), ('music_town.wav', town), ('music_barn.wav', barn),
                 ('music_mouse.wav', mouse), ('music_festival.wav', festival)]:
    write(name, fn())
for name, fn in [('sfx_sleighbells.wav', sleighbells), ('sfx_knock.wav', knock), ('sfx_squeak.wav', squeak),
                 ('sfx_bauble.wav', bauble), ('sfx_sparkle.wav', sparkle), ('sfx_twinkle.wav', twinkle),
                 ('sfx_tada.wav', tada), ('sfx_fanfare.wav', fanfare), ('sfx_clack.wav', clack),
                 ('sfx_bloop.wav', bloop), ('sfx_harp.wav', harp_gliss), ('sfx_unwrap.wav', unwrap)]:
    write(name, fn())
