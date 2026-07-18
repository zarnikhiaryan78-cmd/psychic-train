#!/usr/bin/env python3
"""Generate an ear water removal audio track and a YouTube-ready 1080p video.

The track uses low-frequency pulsed tones and sweeps (100-450 Hz range) that
vibrate water trapped in the ear canal so it can drain out — the same principle
as the ~165 Hz tone Apple Watch plays to eject water from its speaker.

Outputs (written next to this script):
  ear-water-removal.wav   lossless master (not committed, ~30 MB)
  ear-water-removal.mp3   audio-only release
  ear-water-removal.mp4   1080p video with title card, ready for YouTube

Usage:  python3 generate_track.py
Requires: numpy, pillow, imageio-ffmpeg (pip install numpy pillow imageio-ffmpeg)
"""

import os
import subprocess
import wave

import numpy as np

SR = 44100
PEAK = 0.89  # headroom below full scale to avoid clipping after mp3/aac encode
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def envelope(n, ramp_ms=6.0):
    """Linear fade-in/out ramps so bursts start and stop without clicks."""
    env = np.ones(n)
    r = min(int(SR * ramp_ms / 1000), n // 2)
    if r > 0:
        env[:r] = np.linspace(0, 1, r)
        env[-r:] = np.linspace(1, 0, r)
    return env


def tone(freq, dur_s, harmonics=()):
    """Sine burst at freq, optionally with (multiple, amplitude) harmonics."""
    t = np.arange(int(SR * dur_s)) / SR
    y = np.sin(2 * np.pi * freq * t)
    for mult, amp in harmonics:
        y += amp * np.sin(2 * np.pi * freq * mult * t)
    return y * envelope(len(y))


def chirp(f_start, f_end, dur_s):
    """Frequency sweep with continuous phase."""
    t = np.arange(int(SR * dur_s)) / SR
    freqs = np.linspace(f_start, f_end, len(t))
    phase = 2 * np.pi * np.cumsum(freqs) / SR
    return np.sin(phase) * envelope(len(t))


def silence(dur_s):
    return np.zeros(int(SR * dur_s))


def repeat_for(pattern_parts, total_s):
    """Tile a list of segments until the phase reaches total_s seconds."""
    out = []
    n_target = int(SR * total_s)
    n = 0
    while n < n_target:
        for p in pattern_parts:
            out.append(p)
            n += len(p)
            if n >= n_target:
                break
    return np.concatenate(out)


def build_track():
    phases = []

    # Phase A (45 s) — 165 Hz eject pulses, the Apple Watch water-eject frequency.
    phases.append(repeat_for([tone(165, 0.30), silence(0.15)], 45))

    # Phase B (45 s) — descending sweeps 450 -> 90 Hz drag the water downward.
    phases.append(repeat_for([chirp(450, 90, 1.5), silence(0.20)], 45))

    # Phase C (45 s) — alternating 110/220 Hz wobble shakes the droplet loose.
    phases.append(repeat_for([tone(110, 0.25), tone(220, 0.25)], 45))

    # Phase D (45 s) — deep 90 Hz thumps with a touch of 2nd harmonic for punch.
    phases.append(repeat_for([tone(90, 0.18, harmonics=[(2, 0.30)]), silence(0.12)], 45))

    y = np.concatenate([silence(0.5)] + phases + [silence(0.5)])

    # Gentle 2 s fade-out at the very end.
    fade = int(SR * 2)
    y[-fade:] *= np.linspace(1, 0, fade)

    y = y / np.max(np.abs(y)) * PEAK
    return y


def write_wav(path, y):
    pcm = (y * 32767).astype(np.int16)
    stereo = np.column_stack([pcm, pcm]).ravel()
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())


def make_title_card(path):
    from PIL import Image, ImageDraw, ImageFont

    W, H = 1920, 1080
    img = Image.new("RGB", (W, H))
    px = img.load()
    # Vertical deep-blue gradient background.
    for yy in range(H):
        f = yy / H
        px_row = (int(8 + 10 * f), int(16 + 24 * f), int(38 + 52 * f))
        for xx in range(W):
            px[xx, yy] = px_row
    d = ImageDraw.Draw(img)

    def font(size, bold=True):
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

    def center(text, y, f, fill):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)

    # Stylised sound waves around a water drop.
    cx, cy = W // 2, 300
    for r, alpha in [(150, 60), (200, 45), (250, 30)]:
        d.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340,
              fill=(90, 160, 255, alpha), width=6)
    d.ellipse([cx - 55, cy - 40, cx + 55, cy + 90], fill=(70, 140, 235))
    d.polygon([(cx, cy - 110), (cx - 52, cy - 10), (cx + 52, cy - 10)],
              fill=(70, 140, 235))
    d.ellipse([cx - 22, cy + 8, cx + 2, cy + 40], fill=(140, 190, 250))

    center("EAR WATER REMOVAL SOUND", 480, font(88), (235, 242, 255))
    center("Low-frequency tones to help drain water from your ear", 610,
           font(44, bold=False), (150, 180, 220))
    center("Tilt the blocked ear toward the ground", 730, font(40, bold=False),
           (120, 200, 170))
    center("Play at a comfortable volume  •  Repeat if needed", 800,
           font(40, bold=False), (120, 200, 170))
    center("If pain, hearing loss or symptoms persist, see a doctor", 930,
           font(30, bold=False), (110, 130, 165))

    img.save(path)


def main():
    wav_path = os.path.join(OUT_DIR, "ear-water-removal.wav")
    mp3_path = os.path.join(OUT_DIR, "ear-water-removal.mp3")
    mp4_path = os.path.join(OUT_DIR, "ear-water-removal.mp4")
    png_path = os.path.join(OUT_DIR, "title-card.png")

    y = build_track()
    write_wav(wav_path, y)
    print(f"wav: {len(y)/SR:.1f} s -> {wav_path}")

    make_title_card(png_path)
    print(f"title card -> {png_path}")

    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    subprocess.run([ffmpeg, "-y", "-i", wav_path, "-codec:a", "libmp3lame",
                    "-b:a", "192k", mp3_path], check=True, capture_output=True)
    print(f"mp3 -> {mp3_path}")

    subprocess.run([ffmpeg, "-y", "-loop", "1", "-i", png_path, "-i", wav_path,
                    "-c:v", "libx264", "-tune", "stillimage", "-r", "12",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", mp4_path], check=True, capture_output=True)
    print(f"mp4 -> {mp4_path}")


if __name__ == "__main__":
    main()
