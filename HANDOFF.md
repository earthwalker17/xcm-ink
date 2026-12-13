# Production handoff · 2026-12-13

## Widescreen edition

Software 0.2.0. The [V2 plan](docs/plans/v2.md), [architecture](docs/architecture.md)
and [shot list](docs/v2/production.md) cover the timing and design.
The approved [V1 production](docs/archive/v1.md) is preserved at `film-v1.0`.
Use [AGENTS.md](AGENTS.md) for session conventions.

The local V2 reference is `xcm-v2.MP4`. It stays ignored. The public film is
generated from the Python actors, scenery, score, lettering and timed direction
with no local production input. Source frames [100,3340) define the 3240 story
exposures. The last 102 exposures are an original end card. The film has 3342
frames at 30 fps and 5347200 stereo PCM samples per channel.

- Original V1 paths and commands remain in place. Never use unqualified V1
  render or export commands for the widescreen film.
- V2 reels and signatures live under `.local/v2/reels/`. Restart with
  `uv run xcm v2 build --resume`. The full V2 exports go to `output/v2/`.
- Use `uv run xcm v2 verify` for local stream checks. See the
  [reproduction guide](docs/v2/reproduction.md) for optional local comparisons.
- The upper and lower bands of the reference are excluded from the picture
  measurements. Inspect poses and transitions at normal speed, including the
  flash at the pond, the exchange in the village and the final burst of light.

## Local delivery

The viewing copy is `output/v2/XCM-Ink-V2.mp4`. The same folder holds the
lossless RGB master, stereo PCM24 soundtrack, two SRTs and bilingual ASS.
Turn off automatic loading of matching subtitles when reviewing the pen
lettering. All 36 cues are already drawn into both picture streams.

- Both video files have 3342 frames at 2560 × 1080 and 30 fps, or 111.400 s.
  The master and the WAV have identical 48 kHz PCM. The WAV measured
  −14.21 LUFS and −3.41 dBTP. The AAC release measured −14.22 LUFS and
  −3.38 dBTP. The instrumental arrangement and effects use synthesized events.
- Both the production directory and an independent local clone passed the
  60 tests, including interrupted reel recovery, actor placement and
  source-free drawing. The clone also produced study D and the byte-identical
  V1 landscape demo. No V1 recovery step is needed. The original source,
  three font fingerprints, eight reel signatures and digests, and all seven
  recorded V1 outputs were rechecked after the widescreen edit.
- Use `.local/v2/verification.json` for the V2 output digests and technical
  checks. A second copy of the digests is in `.local/v2/output-sha256.txt`.
  The original V1 records remain in `.local/output-sha256.txt` and
  `.local/reels/`. See the [V1 archive](docs/archive/v1.md) for its full map.

## Independent reconstruction

The release code at `c233d3e` was tested in `.local/v2/clean/`, a local
clone with its own environment, no reference movie, private inputs or
pre-existing final reels. The offline build took 65 minutes on this machine.
All 13 reels were drawn again. The MP4, WAV and three subtitle files
matched byte for byte. Both decoded MP4 streams, the FFV1 packets and
the PCM also matched. The two MKV files differed at the container level.
See `.local/v2/rebuild-check.json` for the hashes, `.local/v2/rebuild.log`
for the per-shot times and `.local/v2/release-check.log` for the test sequence.
The independent clone has its own ignored media. Keep the production
directory's `output/v2/` and `.local/v2/reels/` as the recovery set.

## Picture review

Open `.local/v2/report/index.html` for the final private comparison,
`.local/v2/before/report/index.html` for the first pass and
`.local/v2/review.jpg` for an eight-shot comparison. The first MP4 lives
in `.local/v2/before/`. These files and the study stay off GitHub.

The second pass addressed the foreground skull, violet whirlpool, river
stroke, burst behind Nian, hair turn, smoke, crowd, fireworks and light trails.
Mean clipped edge distance fell from 7.0074 to 6.8985 source pixels. Mean
luma SSIM fell from 0.47024 to 0.46474. Only 37 of 108 automatic timing
candidates matched within one frame. The timing and framing goals remain
open. See [review methods and examples](docs/v2/reproduction.md) for the
measurement limits. V1 used a different edit and evaluation area.

For a further art pass, start with poses around 622 and 2349 and the
camera pullback through the pupil. Review the placement of Nian's mark,
rhythm of the holds and the exact shape of the streaks against the local
proofs. Keep the study and new diagnostics out of the drawing path.
