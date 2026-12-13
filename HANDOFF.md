# Production handoff · 2026-12-13

## Start here next time

**Next session — B, supporting cast, physical exchanges and the full pen.**
The maintainer accepts the source-free reconstruction. The current film is
a private working cut. Movie publication still requires approval. Preserve
`film-v1.0` and `film-v2.0`. The latter points to `e1211c0` and stays the
comparison baseline. Pass A changed the program and local previews only.

Read the [refinement brief](docs/plans/v2-refinement.md) and follow B directly.
Review [pass A](docs/v2/pass-a.md), then open the frozen comparison in
`.local/v2/film-v2.0/report/index.html`. Use source frames throughout and
subtract 100 for the output clock. The maintainer allows parallel work on
different actors and lettering. Keep one owner per file and serialize heavy
jobs. Work in English and report to the maintainer in Chinese.

1. Prove the most difficult exchange first. Match the child and sweet at
   1736–1803, the basket at 1845–1904 and the reach at 1555. Stage both
   hands and the prop in a common coordinate system. Carry the shoulders
   and bandaged torso through Nian's new profile at 1644–1659.
2. Check the two fighters and the kneel at 582, 622, 656 and 720. Vary the
   neighbours at 2629, the helper and elder at 2024 and the retreat at 2555.
   Keep the A portrait, wrist and camera controls intact in shared scenes.
3. Add the 148 remaining distinct characters to `script.py`, including
   their optical settings. The four A lines are the pilot. A line changes
   hand automatically once it has full coverage. Proof all 36 lines, the
   long cue 24, fades, English clearance and the title. Compare the ten
   identical V1 lines again with `uv run xcm v2 progress --lettering`.
4. Keep before and after motion proofs, commit the work and update this
   handoff for C. No new brief is needed.

### Completed A · local review

- The [new human model](docs/v2/animation.md) projects the eye through the
  pullback. It stages the glance, open hand, curl, grip, recoil and prayer.
  Waking, turning and flying use the same face. The four pilot lines
  (1, 2, 3, 10) have 26 original [running characters](docs/v2/sound.md).
  The 3390 title drawing matched the frozen code pixel for pixel.
- Open `.local/v2/pass-a/U08-A.mp4` for the 305-frame 1280 × 540 preview
  with the existing synthesized score. `compare-A.mp4` stacks the reference,
  frozen MP4 and A in that order. Both use the same music excerpt from
  output sample 3056000 through 3543999. Playback checks covered the two
  30 fps clips, D, Wake, Turn and Radiance. The decoded mono downmix and
  the WAV excerpt correlated at 0.99967 with a peak lag of zero samples.
- In the same folder, `one.mp4` is the 172-frame first motion proof.
  `two.mp4` is the silent U08 take, `match-*.jpg` are matched stills and
  `beats.jpg` and `around.jpg` show transitions and adjacent scenes.
  `two.csv` compares with the frozen release, `U08-study.csv` holds the
  matching baseline preview. See `pilot.png`, `caption.jpg`, `full*.png` and
  `.local/v2/lettering-review/pairs.png` for the pen and title.
- Matching 540-line U08 previews improved from 0.46281 to 0.50449 SSIM
  and 6.2343 to 5.6425 px. The A score for 2090–2261 was 0.59428. Five
  of six mark samples passed. The beast at 1129 is still high. The four
  lines' aspect and ink errors fell to 2.51% and 3.74%. On all ten lines
  the errors are 5.95% and 11.84%. No new full-cut scores are available.
- Carry the broad first ink strike at 2225, clean edge on the iris at
  2094–2098, thin wrists near 2300 and grouped locks at the turn into
  final triage. The closure and blink timing are deliberate. Review the
  lifted hair and the turn through 2322 together with the beast in C.
- `uv sync --frozen`, `uv run xcm doctor`, 69 tests, D and U08 previews,
  resume, progress and the lettering proof passed. The six frozen V2
  delivery hashes still match. No V1 paths, final reels or exports were
  replaced. The original 13 final signatures describe the frozen code.
  Do not export against them as if they contained A. Use the build and
  archiving steps below only when assembling the candidate in C.

### Remaining production budget

Plan for **two more art sessions and one final review at most**. Combine C and D
if the work is ready. The shares estimate creative effort, excluding unattended
render time. One cold production build took 65 minutes. Allow roughly two
such builds for final delivery and independent verification.

| Session | Effort | Main work and exit evidence |
| --- | ---: | --- |
| B · next | 30% | U03, U06, U07, U10 and village extras. Fix proportions, profiles, contacts and crowd acting. Finish and proof all 174 Chinese characters across 36 cues. |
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

### Frozen cut weaknesses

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

## Widescreen baseline and recovery · film-v2.0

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
- Before A the local analysis commands passed 64 tests in the working checkout.
  All 13 baseline reel signatures and file hashes and the six delivery
  hashes were rechecked. The original clean build below used the earlier
  60-test suite.
- The upper and lower bands of the reference are excluded from the picture
  measurements. Inspect poses and transitions at normal speed, including the
  flash at the pond, the exchange in the village and the final burst of light.

## Frozen local delivery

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

## Frozen picture review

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
