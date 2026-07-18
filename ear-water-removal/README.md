# Ear Water Removal Sound — Tone & Rave Editions

Generated audio/video that helps vibrate trapped water out of the ear canal —
same principle as the ~165 Hz tone Apple Watch plays to eject water from its
speaker. Two editions:

1. **Tone edition** (`ear-water-removal.*`) — pure functional pulses/sweeps.
2. **Rave edition** (`ear-water-rave.*`) — a 130 BPM techno track in A minor
   where the functional frequencies ARE the musical elements, with a
   beat-reactive visualizer video. Made to be genuinely enjoyable to listen to
   and watch, not just endured.

## The science (short version)

- A water droplet trapped in the ear canal is held in place by surface tension
  and adhesion. Millimetre-scale sessile water droplets have mechanical
  resonance frequencies in the tens-to-hundreds of Hz, set by surface tension
  versus droplet mass, and shifting with contact angle and volume (Sharp,
  Farmer & Kelly, 2011, *Langmuir*, doi:10.1021/la201984y). Driving a droplet
  at or near resonance maximises its oscillation, which is the established
  mechanism behind vibration-driven droplet transport and detachment (e.g.
  surface-acoustic-wave droplet actuation, doi:10.4028/www.scientific.net/msf.915.22).
- Apple Watch's Water Lock uses exactly this: it plays pulsed tones around
  165 Hz — near the peak-displacement resonance of a small speaker membrane —
  in roughly ten push/pause cycles so ejected water isn't sucked back in.
- Because the trapped droplet's exact resonance is unknown (it depends on
  droplet size), the track also sweeps 450→90 Hz so it crosses every plausible
  resonance, and the listener tilts the blocked ear down so gravity finishes
  the job once the droplet breaks loose.
- Honesty note: there are no clinical trials of sound-based ear water removal.
  The mechanism is droplet physics plus a very large pile of anecdata from the
  YouTube water-eject genre. Say so in the description; it builds trust.

### Why the rave edition works musically

The physics lands on real notes, so the track is written in **A minor**:

| Functional frequency | Note | Musical role |
| --- | --- | --- |
| 164.8 Hz | E3 | Eject-pulse lead (gated 16ths) |
| 110 / 220 Hz | A2 / A3 | Wobble bass alternation in the drop |
| 98 Hz | G2 | Breakdown deep thumps |
| 450→90 Hz sweeps | — | Downlifters into every drop |
| ~48 Hz kick fundamental | ~G1 | Four-on-the-floor thump |

## Files

| File | Purpose |
| --- | --- |
| `generate_rave.py` | Synthesizes the rave track (numpy + scipy) |
| `render_rave_video.py` | Renders the beat-reactive visualizer + thumbnail |
| `ear-water-rave.mp4` | **Upload this to YouTube** (1080p30) |
| `ear-water-rave.mp3` | Audio-only rave edition |
| `rave-thumbnail.png` | 1280×720 custom thumbnail |
| `generate_track.py` | Original pure-tone edition generator |
| `ear-water-removal.mp4` / `.mp3` | Original tone edition |
| `title-card.png` | Tone edition still frame |

## Rave track structure (2:57, 130 BPM, A minor)

| Time | Section | Functional phase |
| --- | --- | --- |
| 0:00 | Intro — 165 Hz pulse fades in | calibration |
| 0:15 | Build 1 | — |
| 0:30 | **Drop 1 — Eject Pulse** | 165 Hz (E3) gated 16ths |
| 0:59 | **Sweep break** | 450→90 Hz resonance sweeps |
| 1:14 | Build 2 | — |
| 1:29 | **Drop 2 — Wobble** | 110/220 Hz alternation |
| 1:58 | **Breakdown — Deep Thumps** | 98 Hz pulses |
| 2:13 | **Finale — Final Eject** | all frequencies combined |
| 2:43 | Outro | drain + fade |

## Regenerating

```bash
pip install numpy scipy pillow imageio-ffmpeg
python3 generate_rave.py        # -> ear-water-rave.wav + .mp3
python3 render_rave_video.py    # -> ear-water-rave.mp4 + rave-thumbnail.png
```

To make a 1-hour loop version (a proven format in this genre):

```bash
ffmpeg -stream_loop 20 -i ear-water-rave.mp4 -c copy ear-water-rave-1hour.mp4
```

## YouTube upload kit (rave edition)

> **The master, channel-customized version of everything below lives in
> [`UPLOAD-CHECKLIST.md`](UPLOAD-CHECKLIST.md)** — final title, description,
> tags, captions, Studio settings, and the Marketing_Gs growth plan.
> Use that when publishing; this section is kept as background.

**Title options** (pick one):

1. Water Stuck in Your Ear? RAVE It Out 🌊🔊 165 Hz Ear Water Removal Techno
2. The Only Water Eject Sound That Actually SLAPS (165 Hz Rave)
3. This Techno Track Removes Water From Your Ear — Seriously (165 Hz)

**Description:**

> Water stuck in your ear after swimming or a shower? Every other "water
> eject" video makes you sit through three minutes of beeping. This one is an
> actual techno track — and the bassline is the treatment.
>
> The science: trapped water droplets resonate at low frequencies (roughly
> 90–450 Hz depending on droplet size). Drive them at resonance and they shake
> loose so gravity can drain them. Apple Watch ejects speaker water with the
> same trick at 165 Hz — which happens to be the note E. So we wrote the whole
> track in A minor around the functional frequencies: the 165 Hz eject pulse
> is the lead, the resonance sweep is the downlifter, and the 110/220 Hz
> wobble is the drop.
>
> HOW TO USE:
> 1. Tilt your blocked ear toward the ground
> 2. Speaker close to the ear (or earbud in the affected ear)
> 3. Comfortable volume — the frequency does the work, not loudness
> 4. Gently tug your earlobe during the drops
> 5. Run it again if needed (or play the 1-hour loop)
>
> CHAPTERS:
> 0:00 Calibrating — 165 Hz incoming
> 0:15 Build
> 0:30 PHASE 1 — Eject Pulse (165 Hz)
> 0:59 PHASE 2 — Resonance Sweep (450→90 Hz)
> 1:14 Build
> 1:29 PHASE 3 — Wobble (110/220 Hz)
> 1:58 PHASE 4 — Deep Thumps (98 Hz)
> 2:13 FINAL EJECT — All frequencies
> 2:43 Drained
>
> Did it work? Comment which PHASE the water came out on. 💧
>
> ⚠️ Not medical advice. No clinical trials exist for sound-based water
> removal — this is droplet physics and it works best with gravity's help.
> Don't crank the volume. If you have pain, discharge, hearing loss, a
> perforated eardrum, or symptoms lasting more than a day or two, see a
> doctor.

**Tags:** water in ear, ear water removal, water eject, water eject sound,
165hz, remove water from ear, water stuck in ear, swimmers ear, techno,
rave, edm, water removal music, ear cleaning sound, get water out of ear

**Growth playbook:**

- Thumbnail: use `rave-thumbnail.png` ("WATER STUCK IN YOUR EAR? RAVE IT OUT").
- Pin a comment: "Which PHASE did the water come out on? 👇" — the genre's
  comment sections are full of success stories; prompt them.
- Cut 0:30–0:59 (Drop 1) vertically as a YouTube Short / TikTok / Reel with
  the caption "POV: your water eject sound actually slaps" and link the full
  video.
- Upload the 1-hour loop as a second video ("1 HOUR Ear Water Removal Rave")
  and cross-link both — long-watch-time loops are how this genre farms
  watch hours.
- The on-screen phase labels + progress bar are retention devices: viewers
  stay to see the next phase, and the outro asks for the comment.

## Safety notes

- The effect comes from the frequency, not loudness — instruct comfortable
  volume every time the video/description gets reused.
- Visualizer avoids hard strobing; all brightness changes are smoothed
  (photosensitivity safety).
- Master peaks at −0.45 dBFS with soft-clip limiting; no clipping after AAC.
- Not a treatment for infections or blockages other than water.

## References

- Sharp, J. S., Farmer, D. J., & Kelly, J. (2011). Contact angle dependence
  of the resonant frequency of sessile water droplets. *Langmuir*, 27(15),
  9367–9371. https://doi.org/10.1021/la201984y
- Dynamics of a water droplet subjected to forced vibration by surface
  acoustic wave device. *Materials Science Forum*, 915, 22–26.
  https://doi.org/10.4028/www.scientific.net/msf.915.22
- Apple Watch Water Lock / 165 Hz eject mechanism (consumer docs):
  https://waterkick.net/en/devices/apple-watch/ ,
  https://fixphonespeaker.com/
