# Production handoff · 2026-12-13

## Start here next time

**Next session — A, Nian's human performance and the Chinese lettering pilot.**
The maintainer accepts the source-free reconstruction. The current film is
a working cut, **not approved for publication**. Keep the public code,
private viewing copy and future permission to publish the movie separate.
Preserve `film-v1.0` and `film-v2.0`. The latter points to `e1211c0` and is
the comparison baseline. This handoff adds review tools and leaves the film unchanged.

Read the [refinement brief](docs/plans/v2-refinement.md) and follow A directly.
The maintainer has already specified the priorities and allows parallel agents
for different actors and lettering. Give each file one owner. Run costly
renders in sequence. Work in English and report to the maintainer in Chinese.

1. Open `.local/v2/film-v2.0/report/index.html` and
   `.local/v2/film-v2.0/lettering-review/pairs.png`. Watch the local
   `xcm-v2.MP4` and the archived MP4 around the pullback and fist closure.
   Subtract 100 from source frames to locate the output.
2. Start on the eye, face, shoulder and hand in U08, especially 2090–2119
   and 2186–2261. Prove the change in motion before extending the model.
   In parallel redraw the pen on cues 1, 2, 3 and 10 using V1 as the
   visual standard. Keep the V1 outlines local. Protect the end title.
3. Compare against the frozen cut, record defects and improvements, commit
   the work and advance the **next session** entry here. Carry open items into
   the remaining budget. No new brief is needed.

### Remaining production budget

Plan for **three art sessions and one final review at most**. Combine C and D
if the work is ready. The shares estimate creative effort, excluding unattended
render time. One cold production build took 65 minutes. Allow roughly two
such builds for final delivery and independent verification.

| Session | Effort | Main work and exit evidence |
| --- | ---: | --- |
| A · next | 30% | U08 face, hand, hair, costume and pose model. Compare D and the earlier pupil pullback at speed. Review the four pilot lines and the title. |
| B | 30% | U03, U06, U07, U10 and village extras. Fix proportions, profiles, contacts and crowd acting. Finish and proof all 174 Chinese characters across 36 cues. |
| C | 25% | U05, U09, U11, U12. Refine animal anatomy, turns, landings, flight and remaining close-ups. Check all twelve story units for continuity. Produce a complete candidate. |
| D · last | 15% | One bounded correction pass on the largest remaining defects, final encode, matched comparisons, listening, tests and independent rebuild. Give the maintainer the best cut and any misses for review. |

### Acceptance targets

| Measure | Frozen cut | Aim |
| --- | ---: | ---: |
| Acting windows, 1754 frames · mean luma SSIM | 0.42555 | ≥ 0.50 |
| Nian / ensemble windows · SSIM | 0.44265 / 0.41117 | ≥ 0.48 each |
| Entire story, 3240 frames · SSIM | 0.46474 | ≥ 0.50 |
| Acting windows · mean clipped edge distance | 6.4873 px | ≤ 6.0 px |
| Forehead mark within 2% on both axes | 1 of 6 | ≥ 5 of 6 |
| Ten identical lines · mean absolute error in aspect / ink fraction vs V1 | 7.8% / 18.4% | ≤ 4% / ≤ 8% |

The acting windows include scenery. SSIM excludes the lettering band and
cannot measure anatomy, acting or calligraphy. Require normal-speed visual
review and the [performance and pen checks](docs/plans/v2-refinement.md)
even if every number passes. If a target is missed at D, document the gap
and stop for the maintainer's decision. Do not add an automatic fifth session.

### Current weaknesses

- Nian's face is often frontal in a turn. The upper body and hands lag
  behind the intended acting. Hair, robe folds and the changing expression
  need individual timing. The red mark drifts in close-up.
- Group scenes repeat heads, poses and timing. Watch the fighters at 622,
  farmer at 1555, children's exchange at 1736–1803, basket at 1845–1904
  and whisper at 2629. Check how bodies carry weight and pass objects.
- The beast changes direction abruptly at 2349. The attack, crowd reaction
  and final flight need stronger depth and follow-through. Environment
  polish is secondary unless it affects a silhouette or a contact.
- V2 strokes are thin, angular and unevenly slanted. Dense radicals lose
  their structure. V1 has private fitted brush shapes for all 13 cues.
  Its 81 distinct Han characters overlap V2. The remaining 93 need new
  designs. The adjacent English translation, synthesized score, edit,
  aspect ratio and bilingual end credit should survive the next passes.

## Widescreen baseline and recovery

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
- The frozen folder `.local/v2/film-v2.0/` holds the viewing copy, audio,
  subtitles, reports, lettering proof and checksums. The original lossless
  master stays in `output/v2/`. Archive it before replacing that path.
  `.local/v2/before/` is an earlier draft. Do not score against that draft.
- The new local analysis commands passed 64 tests in the working checkout.
  All 13 baseline reel signatures and file hashes and the six delivery
  hashes were rechecked. The original clean build below used the earlier
  60-test suite.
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

Keep all study footage, fitted shapes, private proofs and new diagnostics
outside the drawing path.
