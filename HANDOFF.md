# Production handoff · 2026-12-13

**V1 is complete, accepted and [published on YouTube](https://youtu.be/x8lOpmxyVqc)
by the maintainer.** The software version is 0.1.0. There is no pending V1
render or upload. A longer V2 has been discussed as a possibility. Its brief,
source material, duration, format and creative approach remain open.

## Start here

- [AGENTS.md](AGENTS.md) covers enduring project goals, working language,
  review practice and safe handling of production assets.
- [PROMPT.md](PROMPT.md) contains the opening request in Chinese and English.
  The [complete V1 plan](docs/plans/v1.md) preserves the subsequent proposal.
  The original Chinese plan is also on the production machine at
  `.local/plans/v1-original.zh.md`.
- [README.md](README.md) is the public introduction. The [production guide](docs/production.md)
  describes what shipped, including input schemas, shot boundaries, recovery
  behavior and the measurement method. Prefer it over the historical command list.

## What shipped

The public repository contains the CPU pipeline, tests and an original silent
landscape demo, *Evening Crossing*. The demo can be rebuilt without private
assets. The README shows the demo first, then the linked YouTube cover.
The cover and social preview are promotional illustrations made with ImageGen,
separate from the code-rendered footage. GitHub has a custom social preview.
The repository contains no film or source recordings.

The study redraws a supplied ink-wash sequence from *Boonie Bears: The Hidden
Protector*. Analysis and fitting produce editable paths for each exposure.
Skia draws ink at double linear resolution, with pigment at output resolution.
Paper diffusion, local pose controls and gold particles refine the result.
The instrumental score uses synthesized events with approximate pitches inferred
from a mixed track. The edit removes narration, adds English beneath the Chinese
lettering and replaces the theatrical message with an unofficial study credit.

## Verified results

- All eight units cover 876 frames at 1280 × 720, 30 fps, 29.200 s. All 30
  high-change landmarks matched their reference frames.
- Mean luma SSIM improved from 0.95290 to 0.97102 after reducing paper
  displacement and preserving more fine strokes. Mean contour distance fell
  from 1.0844 to 0.7543 source pixels. SSIM uses half-size luma over the top
  560 source rows, or 448 on the closing card. The largest remaining difference
  was the particle burst at frame 590. Review dry-brush detail and reconstructed
  regions under the old captions when revisiting these shots.
- The lossless master and WAV contained identical 48 kHz stereo 24-bit PCM,
  1,401,600 samples per channel. The AAC edition measured −1.63 dBTP.
  All 13 cues are burned in and exported in both languages.
- Peak renderer memory was 149 MiB excluding the encoder. All eight reels
  passed a second render invocation with resume enabled. A clean public
  checkout passed 16 tests and produced a byte-identical demo in the same environment.
- At handoff, `uv run --frozen xcm doctor` and all 16 tests passed again.
  The source fingerprint, all eight reel signatures and checksums, and the
  seven files in `.local/output-sha256.txt` matched the saved records.

## Local recovery map

Paths below are relative to the original production checkout. A fresh clone
does not include these materials.

| Path | Purpose |
| --- | --- |
| `xcm.MP4` and `.local/analysis.json` | Local reference, fingerprint, absolute source path and frame measurements |
| `private/cues.json` | Approved bilingual text, timings and fitted brush outlines |
| `private/score.json` and `private/direction.json` | Authored instrumental events and per-shot controls |
| `.local/drawings/` | 876 editable drawings, `0000.ink` through `0875.ink` |
| `.local/reels/` | Eight FFV1 reels and their JSON verification records |
| `.local/proof-v1/` and `.local/report/` | First pass and final comparison reports for the same film. Open `index.html` locally in either directory |
| `.local/font-manifest.json` and `.local/output-sha256.txt` | Font fingerprints and final file checksums |
| `output/` | `XCM-Ink.mp4`, `XCM-Ink-Master.mkv`, `XCM-Ink-Soundtrack.wav`, Chinese and English SRTs, bilingual ASS and `Ink-Demo.mp4` |
| `output/YouTube-Thumbnail.jpg` and `output/cover-prompts.md` | Upload cover and both illustration prompts. The public cover copy is `docs/youtube-thumbnail.jpg` |

### Revisit V1 only when requested

The saved cues already contain their outlines. The example transcription in
the guide describes a fresh production. Running `glyphs` again writes a new
cue sheet. Back up approved assets before editing. Rendering prepared drawings
and synthesizing music do not need the reference movie. Comparison does.

```sh
uv run xcm render --all --quality final --resume
uv run xcm audio
uv run xcm export
uv run xcm compare --all --input xcm.MP4
```

These commands can replace local reels, audio, exports, captions and the final
report. For a moved source, regenerate the analysis index before fitting.
`prepare --resume` only skips existing files. Refit affected frames after
changing the source, lettering mask or fitting logic. Rebuild reels without
resume after changing system fonts or native dependencies.

## If a new film is requested

1. Start with the new brief. Decide whether the work follows existing exposures
   or needs original animation. V1 stores a drawing per exposure. Inventing new
   poses may benefit from shared character models or a different scene system.
2. Protect V1 before running any new analysis. The current CLI shares `private/`,
   `.local/` and `output/` across runs. Use a separate project directory or
   introduce edition-specific paths and test isolation before writing new data.
3. Inspect [timeline.py](xcm/timeline.py) and the consumers of its constants.
   Also check fixed frame ranges in fitting and motion, caption and credit
   geometry, sound duration, export settings and quality crops. Changing the
   timeline alone will leave assumptions elsewhere.
4. Test representative difficult shots and a sound cue. Measure time, memory,
   disk growth and recovery on the current machine before planning a longer
   render. Preserve the runnable public demo and document new inputs.
