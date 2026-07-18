# Ear Water Removal Sound

A generated 3-minute audio track of low-frequency pulsed tones and sweeps that
help vibrate trapped water out of the ear canal — the same principle as the
~165 Hz tone Apple Watch plays to eject water from its speaker.

## Files

| File | Purpose |
| --- | --- |
| `generate_track.py` | Generates everything below from scratch |
| `ear-water-removal.mp4` | 1080p video with title card — upload this to YouTube |
| `ear-water-removal.mp3` | Audio-only version |
| `title-card.png` | The video's still frame / thumbnail |

## Track structure (3:02)

| Time | Phase | What it does |
| --- | --- | --- |
| 0:00–0:45 | 165 Hz eject pulses | The classic water-eject frequency, pulsed 300 ms on / 150 ms off |
| 0:45–1:30 | 450→90 Hz descending sweeps | Sweeps drag the droplet downward through the canal |
| 1:30–2:15 | 110/220 Hz alternating wobble | Rapid octave alternation shakes the droplet loose |
| 2:15–3:02 | 90 Hz deep thumps | Strong low-end pulses for stubborn water, then fade out |

## Regenerating

```bash
pip install numpy pillow imageio-ffmpeg
python3 generate_track.py
```

## YouTube upload copy (ready to paste)

**Title:** Ear Water Removal Sound — Get Water Out of Your Ear FAST (165 Hz Tone)

**Description:**

> Water stuck in your ear after swimming or a shower? This 3-minute tone uses
> low-frequency sound waves (the same ~165 Hz principle Apple Watch uses to
> eject water from its speaker) to vibrate trapped water out of your ear canal.
>
> HOW TO USE:
> 1. Tilt your blocked ear toward the ground
> 2. Hold your phone speaker near the ear (or use an earbud in the affected ear)
> 3. Play at a comfortable volume — loud is NOT better
> 4. Gently tug your earlobe while the tones play
> 5. Repeat the video if needed
>
> The track runs through 4 phases: 165 Hz eject pulses, descending sweeps,
> alternating wobble tones, and deep bass thumps.
>
> ⚠️ Disclaimer: This is not medical advice. Do not use at high volume. If you
> have ear pain, discharge, hearing loss, a perforated eardrum, or symptoms
> that last more than a day or two, see a doctor.

**Tags:** water in ear, ear water removal, water stuck in ear, remove water from ear, 165hz, water eject sound, swimmers ear, ear cleaning sound, get water out of ear

## Safety notes

- Instruct viewers to play at a comfortable volume; the effect comes from the
  frequency, not loudness.
- The track peaks at −1 dBFS with click-free fade ramps on every burst.
- Not a treatment for infections or blockages other than water.
