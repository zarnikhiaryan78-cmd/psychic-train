#!/usr/bin/env python3
"""Ear Water Removal RAVE — a 130 BPM techno track whose musical elements ARE
the functional water-ejection frequencies.

The track is written in A minor because the physics lands on real notes:
  * 164.8 Hz (E3)  = the Apple Watch water-eject frequency -> the pulse lead
  * 110 Hz   (A2)  = wobble fundamental -> the drop bass root
  * 98 Hz    (G2)  = deep thump zone -> breakdown thumps
  * 450->90 Hz sweeps = resonance sweeps that cross every plausible droplet
    resonance -> used musically as downlifters into each drop

Millimetre-scale water droplets resonate in the low hundreds of Hz (their
resonance is set by surface tension vs. droplet mass), so driving them at or
near resonance shakes them loose while gravity drains them — hence the
"tilt the blocked ear down" instruction.

Output: ear-water-rave.wav (master) + ear-water-rave.mp3
Usage:  python3 generate_rave.py
Requires: numpy, scipy, imageio-ffmpeg
"""

import os
import subprocess
import wave

import numpy as np
from scipy import signal as sig

SR = 44100
BPM = 130.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Note frequencies (A minor)
A1, E2, G2, A2, B2, C3, E3, G3 = 55.0, 82.41, 98.0, 110.0, 123.47, 130.81, 164.81, 196.0
A3, C4, E4 = 220.0, 261.63, 329.63

# Section layout in bars: (name, start_bar, n_bars)
SECTIONS = [
    ("intro",     0,  8),
    ("build1",    8,  8),
    ("drop1",    16, 16),   # PHASE 1: 165 Hz eject pulse
    ("sweep",    32,  8),   # PHASE 2: 450->90 Hz resonance sweeps
    ("build2",   40,  8),
    ("drop2",    48, 16),   # PHASE 3: 110/220 Hz wobble
    ("breakdown",64,  8),   # PHASE 4: deep 98 Hz thumps
    ("finale",   72, 16),   # all frequencies combined
    ("outro",    88,  8),
]
TOTAL_BARS = 96
TOTAL_S = TOTAL_BARS * BAR
N = int(SR * TOTAL_S)


def t_axis(dur_s):
    return np.arange(int(SR * dur_s)) / SR


def env_ar(n, attack_s, release_s):
    """Attack/exponential-release envelope."""
    e = np.ones(n)
    a = max(1, int(SR * attack_s))
    e[:a] = np.linspace(0, 1, a)
    t = np.arange(n) / SR
    e *= np.exp(-np.maximum(t - attack_s, 0) / release_s)
    return e


def lp(x, cutoff, order=2):
    b, a = sig.butter(order, cutoff / (SR / 2), "low")
    return sig.lfilter(b, a, x)


def hp(x, cutoff, order=2):
    b, a = sig.butter(order, cutoff / (SR / 2), "high")
    return sig.lfilter(b, a, x)


def bp(x, lo, hi, order=2):
    b, a = sig.butter(order, [lo / (SR / 2), hi / (SR / 2)], "band")
    return sig.lfilter(b, a, x)


def saw(freq, dur_s, brightness=15000):
    """Band-limited additive sawtooth."""
    t = t_axis(dur_s)
    y = np.zeros_like(t)
    k = 1
    while k * freq < min(brightness, SR * 0.45):
        y += np.sin(2 * np.pi * k * freq * t) / k
        k += 1
    return y * (2 / np.pi)


def square(freq, dur_s, brightness=8000):
    """Band-limited additive square (odd harmonics)."""
    t = t_axis(dur_s)
    y = np.zeros_like(t)
    k = 1
    while k * freq < min(brightness, SR * 0.45):
        y += np.sin(2 * np.pi * k * freq * t) / k
        k += 2
    return y * (4 / np.pi)


def chirp_sweep(f_start, f_end, dur_s, harmonic=0.3):
    """Continuous-phase frequency sweep — the resonance-crossing downlifter."""
    t = t_axis(dur_s)
    freqs = np.geomspace(f_start, f_end, len(t))
    phase = 2 * np.pi * np.cumsum(freqs) / SR
    y = np.sin(phase) + harmonic * np.sin(2 * phase)
    e = np.ones(len(t))
    r = int(SR * 0.01)
    e[:r] = np.linspace(0, 1, r)
    e[-r:] = np.linspace(1, 0, r)
    return y * e


# ---------------------------------------------------------------- drum voices

def kick_hit():
    """Punchy techno kick: pitch-swept sine 160->48 Hz + click."""
    t = t_axis(0.35)
    f = 48 + 112 * np.exp(-t / 0.012)
    phase = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(phase) * np.exp(-t / 0.10)
    click = hp(np.random.default_rng(7).standard_normal(len(t)), 2500) \
        * np.exp(-t / 0.004) * 0.6
    return np.tanh(1.6 * (body + click))


def hat_hit(open_=False):
    rng = np.random.default_rng(11 if open_ else 12)
    dur, rel, cut = (0.28, 0.09, 5500) if open_ else (0.06, 0.010, 7000)
    n = int(SR * dur)
    return hp(rng.standard_normal(n), cut) * np.exp(-np.arange(n) / SR / rel)


def clap_hit():
    rng = np.random.default_rng(13)
    n = int(SR * 0.30)
    y = np.zeros(n)
    for i, off in enumerate([0.0, 0.011, 0.021]):
        o = int(SR * off)
        seg = rng.standard_normal(n - o) * np.exp(-np.arange(n - o) / SR / 0.012)
        y[o:] += seg * (0.7 + 0.15 * i)
    y += rng.standard_normal(n) * np.exp(-np.arange(n) / SR / 0.07) * 0.5
    return bp(y, 500, 4000)


def thump_hit(freq=G2):
    """Deep tone burst — the functional low-frequency 'shake' pulse."""
    t = t_axis(0.22)
    y = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * 2 * freq * t)
    return y * env_ar(len(t), 0.004, 0.09)


# ------------------------------------------------------------- track assembly

class Mixer:
    def __init__(self):
        self.stems = {}

    def add(self, stem, y, at_s, gain=1.0):
        buf = self.stems.setdefault(stem, np.zeros(N))
        i = int(at_s * SR)
        j = min(N, i + len(y))
        if i < N:
            buf[i:j] += y[: j - i] * gain

    def mixdown(self, gains):
        mix = np.zeros(N)
        for name, buf in self.stems.items():
            mix += buf * gains.get(name, 1.0)
        return mix


def bars_range(name):
    for n, start, length in SECTIONS:
        if n == name:
            return start, start + length
    raise KeyError(name)


def sidechain_env():
    """Pump envelope dipping on every beat — classic rave breathing."""
    env = np.ones(N)
    beat_n = int(SR * BEAT)
    dip = np.concatenate([
        np.linspace(1, 0.25, int(0.01 * SR)),
        0.25 + 0.75 * (np.linspace(0, 1, int(0.28 * SR)) ** 2),
    ])
    kick_sections = ["build1", "drop1", "build2", "drop2", "finale"]
    for name in kick_sections:
        b0, b1 = bars_range(name)
        for beat in range(int((b1 - b0) * 4)):
            i = int((b0 * BAR + beat * BEAT) * SR)
            j = min(N, i + len(dip))
            env[i:j] = np.minimum(env[i:j], dip[: j - i])
    return env


def delay_fx(y, time_s, feedback=0.35, taps=4, mix=0.4):
    out = y.copy()
    d = int(SR * time_s)
    for k in range(1, taps + 1):
        tap = np.zeros_like(y)
        if k * d < len(y):
            tap[k * d:] = y[: len(y) - k * d] * (feedback ** k)
        out += tap * mix
    return out


def build_track():
    m = Mixer()
    kick = kick_hit()
    ch, oh, clap = hat_hit(), hat_hit(open_=True), clap_hit()

    kick_bars = [b for name in ["build1", "drop1", "build2", "drop2", "finale"]
                 for b in range(*bars_range(name))]
    halftime_bars = [b for name in ["sweep", "breakdown"]
                     for b in range(*bars_range(name))]
    groove_bars = kick_bars + halftime_bars

    # Drums
    for b in kick_bars:
        for beat in range(4):
            m.add("kick", kick, b * BAR + beat * BEAT)
    for b in halftime_bars:
        m.add("kick", kick, b * BAR, gain=0.8)
        m.add("clap", clap, b * BAR + 2 * BEAT, gain=0.7)
    for b in groove_bars:
        for beat in range(4):
            m.add("hat", ch, b * BAR + beat * BEAT + BEAT / 2, gain=0.8)
        m.add("hat", oh, b * BAR + 3 * BEAT + BEAT / 2, gain=0.5)
    for b in kick_bars:
        m.add("clap", clap, b * BAR + 1 * BEAT)
        m.add("clap", clap, b * BAR + 3 * BEAT)

    # Intro: 165 Hz eject pulse fading in from a filtered distance + hats
    b0, b1 = bars_range("intro")
    intro_len = (b1 - b0) * BAR
    pulse = square(E3, BEAT / 4 * 0.7, brightness=2000) * env_ar(
        int(SR * BEAT / 4 * 0.7), 0.003, 0.05)
    for b in range(b0, b1):
        for six in range(16):
            m.add("intro_pulse", pulse, b * BAR + six * BEAT / 4,
                  gain=0.5 * ((b - b0 + 1) / (b1 - b0)))
        for beat in range(4):
            m.add("hat", ch, b * BAR + beat * BEAT + BEAT / 2,
                  gain=0.4 * ((b - b0 + 1) / (b1 - b0)))

    # Eject-pulse lead (drop1 + finale): gated 16th E3 square — the 165 Hz phase
    accent = [1, 0, .7, 0, 1, 0, .7, .7, 1, 0, .7, 0, 1, .5, .7, .5]
    for name in ["drop1", "finale"]:
        b0, b1 = bars_range(name)
        for b in range(b0, b1):
            for six in range(16):
                if accent[six]:
                    m.add("eject", pulse, b * BAR + six * BEAT / 4,
                          gain=accent[six])

    # Rolling offbeat bass A1 under drop1/finale
    bass_note = lp(saw(A1, BEAT / 2 * 0.9, brightness=1200), 350) * env_ar(
        int(SR * BEAT / 2 * 0.9), 0.005, 0.12)
    for name in ["drop1", "finale"]:
        b0, b1 = bars_range(name)
        for b in range(b0, b1):
            for eighth in [1, 3, 5, 7]:
                m.add("bass", bass_note, b * BAR + eighth * BEAT / 2)

    # Rave stabs: detuned Am chord on the 'and' of 2 and 4
    stab_dur = 0.22
    stab = np.zeros(int(SR * stab_dur))
    for f in [A3, C4, E4]:
        for det in [0.994, 1.0, 1.006]:
            stab += saw(f * det, stab_dur, brightness=6000)
    stab = lp(stab, 3000) * env_ar(len(stab), 0.004, 0.07) / 9
    stab = delay_fx(stab_padded := np.concatenate(
        [stab, np.zeros(int(SR * BEAT * 2))]), 3 * BEAT / 4, mix=0.5)
    for name in ["drop1", "drop2", "finale"]:
        b0, b1 = bars_range(name)
        for b in range(b0, b1):
            m.add("stab", stab, b * BAR + 1.5 * BEAT, gain=0.8)
            m.add("stab", stab, b * BAR + 3.5 * BEAT, gain=0.6)

    # Wobble bass (drop2 + finale second half): 110/220 Hz eighth alternation
    def wobble_note(freq, cutoff):
        y = square(freq, BEAT / 2, brightness=4000)
        return lp(y, cutoff) * env_ar(int(SR * BEAT / 2), 0.004, 0.30)

    wob_lo = [wobble_note(A2, c) for c in [300, 700, 1400, 2400]]
    wob_hi = [wobble_note(A3, c) for c in [400, 900, 1800, 2800]]
    b0, b1 = bars_range("drop2")
    fb0, fb1 = bars_range("finale")
    finale_wob = range(fb0 + 8, fb1)
    for b in list(range(b0, b1)) + list(finale_wob):
        for eighth in range(8):
            bank = wob_lo if eighth % 2 == 0 else wob_hi
            m.add("wobble", bank[(eighth // 2) % 4],
                  b * BAR + eighth * BEAT / 2, gain=0.9)

    # Resonance sweeps (sweep section): 450->90 Hz downlifters every 2 bars
    b0, b1 = bars_range("sweep")
    swp = chirp_sweep(450, 90, 2 * BAR * 0.95)
    for b in range(b0, b1, 2):
        m.add("sweep", swp, b * BAR, gain=0.8)
    # ... and a 1-bar downlifter into every drop
    lift = chirp_sweep(450, 90, BAR * 0.95)
    for name in ["drop1", "drop2", "finale"]:
        d0, _ = bars_range(name)
        m.add("sweep", lift, (d0 - 1) * BAR, gain=0.7)

    # Pad: Am7 held under sweep + breakdown
    for name in ["sweep", "breakdown"]:
        b0, b1 = bars_range(name)
        dur = (b1 - b0) * BAR
        pad = np.zeros(int(SR * dur))
        for f in [A2, C3, E3, G3]:
            for det in [0.995, 1.005]:
                pad += saw(f * det, dur, brightness=3000)
        pad = lp(pad, 1100) / 8
        e = np.ones(len(pad))
        a = int(SR * 1.5)
        e[:a] = np.linspace(0, 1, a)
        e[-a:] = np.linspace(1, 0, a)
        m.add("pad", pad * e, b0 * BAR, gain=0.5)

    # Breakdown: deep 98 Hz thumps on quarter notes — the functional shake
    b0, b1 = bars_range("breakdown")
    th = thump_hit(G2)
    for b in range(b0, b1):
        for beat in range(4):
            m.add("thump", th, b * BAR + beat * BEAT, gain=1.0)

    # Risers into each drop: filtered noise swell over the last 2 build bars
    rng = np.random.default_rng(21)
    for name in ["build1", "build2"]:
        b0, b1 = bars_range(name)
        dur = 2 * BAR
        nse = rng.standard_normal(int(SR * dur))
        swell = hp(nse, 800) * (np.linspace(0, 1, len(nse)) ** 2)
        m.add("riser", swell, (b1 - 2) * BAR, gain=0.35)
        gliss = chirp_sweep(E3, E4, dur, harmonic=0.2) * np.linspace(0, 1, int(SR * dur))
        m.add("riser", gliss, (b1 - 2) * BAR, gain=0.3)

    # Outro: eject pulse thins out and filters away
    b0, b1 = bars_range("outro")
    for b in range(b0, b1):
        fade = 1 - (b - b0) / (b1 - b0)
        for six in [0, 4, 8, 12]:
            m.add("intro_pulse", pulse, b * BAR + six * BEAT / 4, gain=0.5 * fade)
        for beat in range(4):
            m.add("hat", ch, b * BAR + beat * BEAT + BEAT / 2, gain=0.4 * fade)

    # Mixdown with sidechain pumping on sustained stems
    pump = sidechain_env()
    for name in ["bass", "wobble", "pad", "stab", "riser", "intro_pulse"]:
        if name in m.stems:
            m.stems[name] *= pump

    mix = m.mixdown({
        "kick": 1.0, "hat": 0.35, "clap": 0.5, "eject": 0.55, "bass": 0.75,
        "stab": 0.45, "wobble": 0.8, "sweep": 0.6, "pad": 0.5, "thump": 0.9,
        "riser": 0.8, "intro_pulse": 0.5,
    })

    mix = np.tanh(1.3 * mix / np.max(np.abs(mix)))
    mix = mix / np.max(np.abs(mix)) * 0.95
    fade = int(SR * 2)
    mix[-fade:] *= np.linspace(1, 0, fade)
    return mix


def write_wav(path, y):
    pcm = (y * 32767).astype(np.int16)
    stereo = np.column_stack([pcm, pcm]).ravel()
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())


def main():
    wav_path = os.path.join(OUT_DIR, "ear-water-rave.wav")
    mp3_path = os.path.join(OUT_DIR, "ear-water-rave.mp3")

    print(f"rendering {TOTAL_S:.1f}s at {BPM:.0f} BPM ...")
    y = build_track()
    write_wav(wav_path, y)
    print(f"wav -> {wav_path}")

    for name, start, length in SECTIONS:
        s = start * BAR
        seg = y[int(SR * s): int(SR * (s + length * BAR))]
        print(f"  {name:9s} {int(s//60)}:{s%60:04.1f}  rms {np.sqrt(np.mean(seg**2)):.3f}")

    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([ffmpeg, "-y", "-i", wav_path, "-codec:a", "libmp3lame",
                    "-b:a", "256k", mp3_path], check=True, capture_output=True)
    print(f"mp3 -> {mp3_path}")


if __name__ == "__main__":
    main()
