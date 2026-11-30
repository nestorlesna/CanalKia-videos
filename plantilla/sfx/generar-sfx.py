# Efectos de sonido sintetizados localmente (sin licencias de terceros): python plantilla/sfx/generar-sfx.py
# Genera en plantilla/sfx/: splash, slurp, estornudo, llaves, correa, bolsa, olas, viento, silbato (.wav 44,1 kHz mono).
# Deterministas (semilla fija). Solo numpy.
import math
import os
import wave

import numpy as np

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(1234)


def t_(d):
    return np.arange(int(SR * d)) / SR


def biquad(x, kind, f0, q=0.7):
    w0 = 2 * math.pi * f0 / SR
    al = math.sin(w0) / (2 * q)
    c = math.cos(w0)
    if kind == "lp":
        b = [(1 - c) / 2, 1 - c, (1 - c) / 2]
    elif kind == "hp":
        b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]
    else:  # bp
        b = [al, 0, -al]
    a = [1 + al, -2 * c, 1 - al]
    b = [v / a[0] for v in b]
    a = [1, a[1] / a[0], a[2] / a[0]]
    y = np.zeros_like(x)
    x1 = x2 = y1 = y2 = 0.0
    for i in range(len(x)):
        v = b[0] * x[i] + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2
        x2, x1, y2, y1 = x1, x[i], y1, v
        y[i] = v
    return y


def sweep_bp(x, f_from, f_to, q=4.0, block=256):
    """pasabanda con centro que barre (por bloques)"""
    y = np.zeros_like(x)
    n = len(x)
    for s in range(0, n, block):
        f = f_from + (f_to - f_from) * (s / max(1, n - 1))
        y[s:s + block] = biquad(x[max(0, s - 64):s + block], "bp", f, q)[-len(x[s:s + block]):]
    return y


def env(n, a, r, curve=3.0):
    e = np.ones(n)
    na, nr = int(SR * a), int(SR * r)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** curve
    return e


def save(name, x, peak=0.7, fade=0.01):
    x = np.asarray(x, dtype=float)
    nf = int(SR * fade)
    if nf:
        x[:nf] *= np.linspace(0, 1, nf)
        x[-nf:] *= np.linspace(1, 0, nf)
    m = np.max(np.abs(x)) or 1
    x = x / m * peak
    with wave.open(os.path.join(HERE, f"{name}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print("ok", name, round(len(x) / SR, 2), "s")


def place(out, sig, at):
    i = int(at * SR)
    j = min(len(out), i + len(sig))
    out[i:j] += sig[: j - i]


# splash: golpe de agua + "bloop" + gotitas
d = 1.0
x = np.zeros(int(SR * d))
n = rng.standard_normal(int(SR * 0.5))
place(x, biquad(n, "lp", 2500) * np.exp(-t_(0.5) * 7), 0.0)
tb = t_(0.16)
place(x, 0.8 * np.sin(2 * math.pi * (620 * tb - 1400 * tb ** 2)) * np.exp(-tb * 18), 0.01)
for k in range(9):
    tt = t_(0.05)
    f = rng.uniform(1400, 3200)
    place(x, 0.25 * np.sin(2 * math.pi * f * tt * (1 - tt * 4)) * np.exp(-tt * 70), 0.12 + rng.uniform(0, 0.6))
save("splash", x, 0.75)

# slurp: tres lamidas (ruido con pasabanda que sube)
x = np.zeros(int(SR * 0.75))
for k, at in enumerate([0.0, 0.24, 0.48]):
    nn = rng.standard_normal(int(SR * 0.16))
    s = sweep_bp(nn, 350, 1600, q=5) * np.hanning(len(nn))
    place(x, s * (1 - 0.15 * k), at)
save("slurp", x, 0.7)

# estornudo: "aaa" que sube + "chis" de ruido
x = np.zeros(int(SR * 0.75))
ta = t_(0.36)
f = 260 + 260 * (ta / 0.36)
ph = 2 * math.pi * np.cumsum(f) / SR
voz = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (ta / 0.36) ** 2 * 0.5
place(x, biquad(voz + 0.05 * rng.standard_normal(len(ta)), "lp", 2200), 0.0)
nn = rng.standard_normal(int(SR * 0.24))
place(x, biquad(nn, "hp", 2500) * np.exp(-t_(0.24) * 12) * 1.4, 0.38)
save("estornudo", x, 0.7)


def jingle(dur, hits, base=(2870, 3150, 4230, 5370, 6620), decay=26):
    x = np.zeros(int(SR * dur))
    for k in range(hits):
        tt = t_(0.35)
        tone = sum(np.sin(2 * math.pi * f * rng.uniform(0.97, 1.03) * tt + rng.uniform(0, 6)) / (i + 1) for i, f in enumerate(base))
        place(x, tone * np.exp(-tt * decay) * rng.uniform(0.5, 1), rng.uniform(0, dur - 0.36))
    return biquad(x, "hp", 1800)


save("llaves", jingle(0.85, 7), 0.55)
save("correa", jingle(0.9, 11, base=(2100, 2950, 3800, 4700), decay=30), 0.55)

# bolsa: crujidos
x = np.zeros(int(SR * 0.8))
for k in range(70):
    cl = rng.standard_normal(int(SR * rng.uniform(0.002, 0.012)))
    place(x, cl * rng.uniform(0.2, 1), rng.uniform(0, 0.78))
save("bolsa", biquad(x, "hp", 1500), 0.5)

# olas: ruido grave que crece y se va
d = 4.0
nn = rng.standard_normal(int(SR * d))
o = biquad(biquad(nn, "lp", 900), "lp", 1400)
e = np.sin(np.pi * t_(d) / d) ** 1.5
save("olas", o * e + 0.25 * biquad(nn, "hp", 3000) * e ** 3, 0.5, fade=0.2)

# viento: ruido de banda media con vaivén lento
d = 3.0
nn = rng.standard_normal(int(SR * d))
v = sweep_bp(nn, 380, 760, q=1.4, block=512)
e = (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t_(d))) * env(len(nn), 0.4, 0.6, 1.5)
save("viento", v * e, 0.45, fade=0.1)

# silbato de árbitro
d = 0.8
tt = t_(d)
f = 2900 + 30 * np.sin(2 * np.pi * 5 * tt)
ph = 2 * np.pi * np.cumsum(f) / SR
s = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * (0.65 + 0.35 * np.sign(np.sin(2 * np.pi * 32 * tt)))
s = s * env(len(tt), 0.02, 0.12, 1.5) + 0.04 * rng.standard_normal(len(tt))
save("silbato", s, 0.45)
