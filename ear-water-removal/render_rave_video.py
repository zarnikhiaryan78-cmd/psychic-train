#!/usr/bin/env python3
"""Render the beat-reactive visualizer video for the ear-water rave track.

Layers: section-tinted gradient background breathing with bass energy,
kick-triggered expanding rings, a pulsing water drop, a 72-bar radial
spectrum, phase labels with the functional frequency of each section, and
a progress bar. Deliberately avoids hard strobing (photosensitivity safety) —
all brightness changes are smoothed.

Output: ear-water-rave.mp4 (1080p30, H.264 + AAC)
Usage:  python3 render_rave_video.py   (run generate_rave.py first)
"""

import math
import os
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
CX, CY = W // 2, 460
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

BPM = 130.0
BAR = 4 * 60.0 / BPM

# (name, start_bar, n_bars, label, accent RGB)
SECTIONS = [
    ("intro",     0,  8, "CALIBRATING · 165 Hz PULSE INCOMING",        (40, 120, 255)),
    ("build1",    8,  8, "STAND BY — TILT YOUR BLOCKED EAR DOWN",      (0, 200, 255)),
    ("drop1",    16, 16, "PHASE 1 · EJECT PULSE · 165 Hz (E3)",   (0, 255, 200)),
    ("sweep",    32,  8, "PHASE 2 · RESONANCE SWEEP · 450→90 Hz", (170, 90, 255)),
    ("build2",   40,  8, "PRESSURE BUILDING…",                          (255, 120, 200)),
    ("drop2",    48, 16, "PHASE 3 · WOBBLE · 110/220 Hz (A2/A3)", (255, 60, 180)),
    ("breakdown",64,  8, "PHASE 4 · DEEP THUMPS · 98 Hz (G2)",    (80, 100, 255)),
    ("finale",   72, 16, "FINAL EJECT · ALL FREQUENCIES",              (255, 140, 40)),
    ("outro",    88,  8, "DRAINED · DID IT WORK? COMMENT BELOW",       (120, 160, 255)),
]


def font(size):
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)


def load_audio(path):
    w = wave.open(path)
    sr = w.getframerate()
    y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)[::2] / 32768.0
    return y, sr


def analyze(y, sr):
    """Per-frame features: bass energy, 72 log-spaced spectrum bars, kicks."""
    hop = sr // FPS
    n_frames = len(y) // hop
    win = 4096
    freqs = np.fft.rfftfreq(win, 1 / sr)
    edges = np.geomspace(40, 14000, 73)
    bins = [np.where((freqs >= edges[i]) & (freqs < edges[i + 1]))[0]
            for i in range(72)]
    bass_mask = (freqs >= 30) & (freqs < 160)

    bass = np.zeros(n_frames)
    bars = np.zeros((n_frames, 72))
    hann = np.hanning(win)
    for i in range(n_frames):
        seg = y[i * hop: i * hop + win]
        if len(seg) < win:
            seg = np.pad(seg, (0, win - len(seg)))
        spec = np.abs(np.fft.rfft(seg * hann))
        bass[i] = spec[bass_mask].sum()
        for j, idx in enumerate(bins):
            bars[i, j] = spec[idx].mean() if len(idx) else 0.0

    bass /= np.percentile(bass, 98) + 1e-9
    bass = np.clip(bass, 0, 1.2)
    bars = np.log1p(8 * bars / (np.percentile(bars, 98) + 1e-9))
    bars = np.clip(bars / (bars.max() + 1e-9) * 1.6, 0, 1)

    # smooth (fast attack, slower release)
    bass_s = np.copy(bass)
    for i in range(1, n_frames):
        bass_s[i] = max(bass[i], bass_s[i - 1] * 0.82)
    bars_s = np.copy(bars)
    for i in range(1, n_frames):
        bars_s[i] = np.maximum(bars[i], bars_s[i - 1] * 0.72)

    # kick onsets from bass flux
    kicks = []
    flux = np.diff(bass, prepend=bass[0])
    thr = np.percentile(flux, 97)
    last = -10
    for i in range(n_frames):
        if flux[i] > thr and bass[i] > 0.35 and i - last >= 5:
            kicks.append(i)
            last = i
    return bass_s, bars_s, kicks


def section_at(t):
    for name, start, nbars, label, accent in SECTIONS:
        if start * BAR <= t < (start + nbars) * BAR:
            return name, label, accent
    return SECTIONS[-1][0], SECTIONS[-1][3], SECTIONS[-1][4]


def make_backgrounds():
    """One tinted gradient column per section, shape (H, 1, 3); the frame
    loop scales it by bass brightness and repeats it across the width."""
    ramp = (np.linspace(0.25, 1.0, H) ** 1.4)[:, None, None]
    bgs = {}
    for name, _, _, _, (r, g, b) in SECTIONS:
        base = np.array([18 + r * 0.10, 16 + g * 0.10, 30 + b * 0.16])
        bgs[name] = (ramp * base[None, None, :]).astype(np.float32)
    return bgs


def drop_polygon(scale_x, scale_y):
    """Teardrop outline: circle bottom + pointed top."""
    pts = []
    for deg in range(-40, 221, 4):
        a = math.radians(deg)
        pts.append((CX + 130 * scale_x * math.cos(a),
                    CY + 60 + 110 * scale_y * math.sin(a)))
    pts.append((CX, CY - 190 * scale_y))
    return pts


def draw_frame(i, bass_s, bars_s, kicks_recent, total_s):
    t = i / FPS
    name, label, accent = section_at(t)
    b = float(bass_s[i])

    col = np.clip(BGS[name] * (0.75 + 0.45 * min(b, 1.0)), 0, 255).astype(np.uint8)
    img = Image.fromarray(np.repeat(col, W, axis=1), "RGB")
    d = ImageDraw.Draw(img)

    # kick rings expanding from the drop
    for k in kicks_recent:
        age = (i - k) / FPS
        r = 240 + age * 850
        fade = max(0.0, 1.0 - age / 1.3) ** 1.5
        col = tuple(int(c * fade * 0.8) for c in accent)
        d.ellipse([CX - r, CY - r * 0.92, CX + r, CY + r * 0.92],
                  outline=col, width=max(2, int(10 * fade)))

    # radial spectrum bars
    r0 = 250
    for j in range(72):
        a = math.radians(j * 5 - 90)
        mag = float(bars_s[i, j])
        ln = 30 + 215 * mag
        mixw = j / 71
        col = tuple(int(accent[c] * (0.35 + 0.65 * mag) * (0.6 + 0.4 * mixw)
                        + 40 * mag) for c in range(3))
        x0, y0 = CX + r0 * math.cos(a), CY + r0 * math.sin(a)
        x1, y1 = CX + (r0 + ln) * math.cos(a), CY + (r0 + ln) * math.sin(a)
        d.line([x0, y0, x1, y1], fill=col, width=7)

    # pulsing water drop (squash on bass)
    sx, sy = 1 + 0.10 * b, 1 + 0.22 * b
    glow = tuple(min(255, int(c * 0.5 + 60)) for c in accent)
    d.polygon(drop_polygon(sx * 1.12, sy * 1.12), fill=glow)
    d.polygon(drop_polygon(sx, sy), fill=(235, 245, 255))
    d.ellipse([CX - 40, CY + 10, CX + 5, CY + 80], fill=accent)

    # header with channel branding
    d.text((60, 32), "MARKETING_GS", font=F28, fill=accent)
    d.text((60, 66), "EAR WATER REMOVAL RAVE", font=F42, fill=(235, 242, 255))
    bpm_txt = "130 BPM · A MINOR · 3:00"
    d.text((W - 60 - d.textlength(bpm_txt, font=F36), 48), bpm_txt,
           font=F36, fill=(150, 180, 220))

    # section label + persistent instruction (outro swaps in the subscribe CTA)
    lw = d.textlength(label, font=F64)
    d.text(((W - lw) / 2, 795), label, font=F64, fill=accent)
    if name == "outro":
        instr = "SUBSCRIBE · MARKETING_GS  ·  MORE SOUND TOOLS COMING"
    else:
        instr = "SPEAKER CLOSE TO EAR  ·  COMFORTABLE VOLUME  ·  BLOCKED EAR DOWN"
    iw = d.textlength(instr, font=F32)
    d.text(((W - iw) / 2, 885), instr, font=F32, fill=(170, 195, 230))

    # progress bar with phase ticks
    x0, x1, yb = 160, W - 160, 975
    d.rounded_rectangle([x0, yb, x1, yb + 16], 8, fill=(38, 48, 78))
    px = x0 + (x1 - x0) * (t / total_s)
    d.rounded_rectangle([x0, yb, px, yb + 16], 8, fill=accent)
    for _, start, _, _, _ in SECTIONS[1:]:
        tx = x0 + (x1 - x0) * (start * BAR / total_s)
        d.line([tx, yb - 4, tx, yb + 20], fill=(90, 110, 150), width=3)
    mm, ss = divmod(int(t), 60)
    tm, ts = divmod(int(total_s), 60)
    d.text((x0, yb + 28), f"{mm}:{ss:02d}", font=F28, fill=(150, 180, 220))
    tt = f"{tm}:{ts:02d}"
    d.text((x1 - d.textlength(tt, font=F28), yb + 28), tt, font=F28,
           fill=(150, 180, 220))

    return np.asarray(img, dtype=np.uint8)


def make_thumbnail(path):
    img = Image.new("RGB", (1280, 720))
    px = np.zeros((720, 1280, 3), np.float32)
    ramp = (np.linspace(0.2, 1.0, 720) ** 1.3)[:, None]
    px[:, :, 0] = ramp * 30
    px[:, :, 1] = ramp * 20
    px[:, :, 2] = ramp * 80
    img = Image.fromarray(px.astype(np.uint8))
    d = ImageDraw.Draw(img)
    cx, cy = 1020, 300
    for r, w_ in [(150, 10), (210, 8), (270, 6)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0, 255, 200), width=w_)
    d.polygon([(cx, cy - 130), (cx - 62, cy - 10), (cx + 62, cy - 10)],
              fill=(80, 160, 255))
    d.ellipse([cx - 65, cy - 55, cx + 65, cy + 95], fill=(80, 160, 255))
    d.ellipse([cx - 28, cy + 5, cx + 2, cy + 45], fill=(190, 225, 255))
    d.text((70, 90), "WATER STUCK", font=font(110), fill=(255, 255, 255))
    d.text((70, 215), "IN YOUR EAR?", font=font(110), fill=(255, 255, 255))
    d.text((70, 390), "RAVE IT OUT", font=font(96), fill=(0, 255, 200))
    d.rounded_rectangle([70, 540, 560, 640], 22, fill=(255, 60, 180))
    d.text((100, 558), "165 Hz · 130 BPM", font=font(56), fill=(255, 255, 255))
    d.text((900, 660), "MARKETING_GS", font=font(34), fill=(150, 180, 255))
    img.save(path)


def main():
    wav_path = os.path.join(OUT_DIR, "ear-water-rave.wav")
    mp4_path = os.path.join(OUT_DIR, "ear-water-rave.mp4")

    y, sr = load_audio(wav_path)
    total_s = len(y) / sr
    print(f"analyzing {total_s:.1f}s of audio ...")
    bass_s, bars_s, kicks = analyze(y, sr)
    n_frames = len(bass_s)
    kick_set = np.array(kicks)
    print(f"{n_frames} frames, {len(kicks)} kick onsets")

    make_thumbnail(os.path.join(OUT_DIR, "rave-thumbnail.png"))
    print("thumbnail -> rave-thumbnail.png")

    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ffmpeg, "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "pipe:",
           "-i", wav_path,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-shortest", "-movflags", "+faststart", mp4_path]
    log = open(os.path.join(OUT_DIR, "ffmpeg-render.log"), "wb")
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=log)
    for i in range(n_frames):
        recent = kick_set[(kick_set <= i) & (kick_set > i - int(1.3 * FPS))]
        frame = draw_frame(i, bass_s, bars_s, recent, total_s)
        assert frame.shape == (H, W, 3), frame.shape
        proc.stdin.write(frame.tobytes())
        if i % 300 == 0:
            print(f"  frame {i}/{n_frames} ({i / FPS:.0f}s)")
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed — see ffmpeg-render.log")
    print(f"mp4 -> {mp4_path}")


BGS = make_backgrounds()
F64, F42, F36, F32, F28 = font(64), font(42), font(36), font(32), font(28)

if __name__ == "__main__":
    main()
