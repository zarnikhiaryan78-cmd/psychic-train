# Upload Checklist — Ear Water Removal Rave (Marketing_Gs)

Master checklist for publishing `ear-water-rave.mp4` on the Marketing_Gs
channel. `[x]` = already done in this repo. `[ ]` = do it in YouTube Studio
at upload time (can't be done from files).

**Channel context:** Marketing_Gs is small, and this genre is search-driven,
not subscriber-driven — viewers arrive from "water stuck in ear" searches at
the moment they need it. That means packaging (title/thumbnail/description)
does ~all the work, and a small channel can rank. Play the search game hard.

---

## 1. Content & production

- [x] Functional value is real: each section verified by spectrum analysis to
      carry its frequency band (165 Hz pulse, 450→90 Hz sweep, 110/220 wobble,
      98 Hz thumps)
- [x] Hook in the first 5 seconds: pulse fades in immediately + on-screen
      instruction, no dead intro
- [x] Retention devices: phase labels with a visible arc (Phase 1→4→Final),
      color change per section, progress bar with phase ticks
- [x] Watchability: beat-reactive visualizer (pulsing drop, kick rings,
      radial spectrum) — not a static image
- [x] Channel branding: MARKETING_GS in the header of every frame
- [x] Outro engagement ask baked in: "DID IT WORK? COMMENT BELOW" +
      "SUBSCRIBE · MARKETING_GS · MORE SOUND TOOLS COMING"
- [x] Audio master: −0.45 dBFS peak, soft-clip limited, no clipping after AAC
- [x] Photosensitivity safety: no hard strobes, smoothed brightness only
- [x] Tech spec: 1080p30, H.264 High + AAC 192k, faststart for instant playback
- [x] Honest science framing (droplet resonance physics; no fake medical claims)

## 2. Title (SEO)

- [x] **Final title (58 chars, keyword front-loaded):**

      `Get Water Out of Your Ear FAST 🌊 165 Hz Water Eject Rave`

      Why: "get water out of your ear" is the highest-intent search phrase;
      "water eject" + "165 Hz" catch the genre searches; "FAST" is the
      click-trigger; "Rave" is the differentiator. Under 60 chars so it never
      truncates in search/suggested.
- [x] Backup A/B titles (swap after 48h if CTR < 4%):
      - `The Only Water Eject Sound That Actually SLAPS (165 Hz Rave)`
      - `Water Stuck in Your Ear? RAVE It Out 🌊 165 Hz Eject Techno`

## 3. Description (SEO)

- [x] Written below — first 125 characters carry the main keywords (that's
      what shows in search snippets), chapters for the chapter bar + key
      moments in search, 3 hashtags, honest disclaimer, subscribe line.

```
Water stuck in your ear? This 165 Hz water eject sound is an actual rave
track — tilt your blocked ear down and let the bass shake the water out.

HOW TO GET WATER OUT OF YOUR EAR WITH THIS VIDEO:
1. Tilt your blocked ear toward the ground
2. Speaker close to the ear (or earbud in the affected ear)
3. Comfortable volume — the frequency does the work, NOT loudness
4. Gently tug your earlobe during the drops
5. Water still stuck? Run it again or play our 1-hour loop

THE SCIENCE: Trapped water droplets resonate at low frequencies (about
90–450 Hz depending on droplet size). Driving them at resonance shakes them
loose so gravity can drain them — Apple Watch ejects speaker water the same
way with a pulsed 165 Hz tone. 165 Hz happens to be the note E, so we wrote
a whole techno track in A minor around the functional frequencies: the
165 Hz eject pulse is the lead, the resonance sweep is the downlifter, and
the 110/220 Hz wobble is the drop.

CHAPTERS:
0:00 Calibrating — 165 Hz incoming (tilt your ear now)
0:15 Build
0:30 PHASE 1 — Eject Pulse (165 Hz)
0:59 PHASE 2 — Resonance Sweep (450→90 Hz)
1:14 Build
1:29 PHASE 3 — Wobble (110/220 Hz)
1:58 PHASE 4 — Deep Thumps (98 Hz)
2:13 FINAL EJECT — All frequencies
2:43 Drained — did it work?

💧 Did it work? Comment which PHASE the water came out on.
🔔 Subscribe to Marketing_Gs for more sound tools.

⚠️ Not medical advice. There are no clinical trials of sound-based water
removal — this is droplet physics, and it works best with gravity's help.
Don't crank the volume. If you have ear pain, discharge, hearing loss, a
perforated eardrum, or symptoms lasting more than a day or two, see a
doctor.

#WaterEject #EarWaterRemoval #165Hz
```

## 4. Tags (≤500 chars — paste as-is)

- [x] `water in ear, get water out of ear, water stuck in ear, ear water
      removal, water eject, water eject sound, 165hz, 165 hz sound, remove
      water from ear, how to get water out of your ear, swimmers ear, ear
      unclogging sound, water in ear after swimming, ear cleaning sound,
      water removal sound, techno, rave, sound tool`

## 5. Thumbnail

- [x] Custom 1280×720 PNG under 2 MB: `rave-thumbnail.png` — huge readable
      text ("WATER STUCK IN YOUR EAR?"), neon accent, single focal droplet,
      Marketing_Gs branding, readable at 120px wide
- [ ] Upload it (don't let YouTube pick a frame)
- [ ] After 48h check CTR in Studio; below ~4% → test the alternate title

## 6. Captions / accessibility

- [x] English SRT written: `ear-water-rave.en.srt` — phase announcements,
      instructions, and music descriptions (YouTube indexes caption text:
      free SEO)
- [ ] Upload it: Studio → Subtitles → English → Upload file → With timing

## 7. Upload settings (YouTube Studio)

- [ ] Rename the file before uploading to
      `get-water-out-of-your-ear-165hz-rave.mp4` (YouTube reads filenames)
- [ ] Audience: **Not made for kids**
- [ ] Altered content question: answer No — synthetic music/visualizer is not
      realistic-deepfake content (nothing depicts real people/events)
- [ ] Category: **Howto & Style** (matches search intent better than Music)
- [ ] Video language: English
- [ ] License: Standard YouTube
- [ ] Allow embedding: ON (lets blogs/forums spread it)
- [ ] Comments: ON, hold potentially inappropriate for review
- [ ] Add to a new playlist: **"Sound Tools"** (seeds the series)

## 8. After upload (first hour)

- [ ] Pin your own comment: `Which PHASE did the water come out on? 👇`
- [ ] End screen (last 15s): Subscribe element + "next video" slot (point it
      at the 1-hour loop once uploaded)
- [ ] Add an info Card at 2:40 linking the 1-hour loop
- [ ] Channel watermark subscribe button: Studio → Customization → Branding

## 9. Growth plan (first 2 weeks)

- [ ] Upload the 1-hour loop as video #2:
      `ffmpeg -stream_loop 20 -i ear-water-rave.mp4 -c copy ear-water-rave-1hour.mp4`
      Title: `1 HOUR Water Eject Rave 🌊 165 Hz — Get Water Out of Your Ear`
      Cross-link both videos via cards + end screens + descriptions
- [ ] Cut Drop 1 (0:30–0:59) vertically → YouTube Short, caption
      "POV: your water eject sound actually slaps" → link full video in the
      Short's description + pinned comment
- [ ] Reply to every comment in the first 48 hours (comment velocity is a
      ranking signal, and this genre's comments are full of "IT WORKED")
- [ ] Series roadmap for topical authority (each is the same pipeline with
      different parameters): phone speaker version, AirPods/earbuds version,
      bass-boosted version, lo-fi/sleep version, 8-hour loop
- [ ] Check Studio → Analytics → Reach: if impressions come from search →
      double down on more search phrases; if from suggested → make the next
      video soon so YouTube chains them

## 10. Verification status

- [x] MP4 plays start to finish, 2:57, audio in sync
- [x] Frequencies verified by FFT per section
- [x] Chapters timestamps match section starts (±0.5s)
- [x] SRT timing matches sections
- [x] Thumbnail text readable at small size
- [x] All assets committed to the repo
