# Production handoff · 2026-12-14

## Start here next time

**Next session — B, supporting cast and crowds first, then the full pen.**
The maintainer accepts the source-free reconstruction. The current film is
a private working cut. Movie publication still requires approval. Preserve
`film-v1.0` and `film-v2.0`. The latter points to `e1211c0` and stays the
comparison baseline. A, A+ and the Nian retake changed the program and local
previews only.

Read the [refinement brief](docs/plans/v2-refinement.md) and follow B directly.
Review [A+ across the film](docs/v2/pass-a-plus.md) and the
[A lettering pilot](docs/v2/pass-a.md). Start with the retake below.
The frozen comparison is in `.local/v2/film-v2.0/report/index.html`.
Use source frames throughout and subtract 100 for the output clock.
The maintainer allows parallel work on different actors and lettering.
Keep one owner per file and serialize heavy jobs. Work in English and report to the maintainer in Chinese.

The maintainer wants each session to use its available workload for the
whole subject. Begin with the hardest short proof, then carry the design
through every appearance. Review the full cut and the weak transitions
before closing a pass. Target 0.60–0.80 SSIM where possible. Keep the
same crop, timing and windows. Report both increases and regressions.

1. Start with U03. Compare the two fighters and the kneel at 582, 622,
   656 and 720. At 620–625 the heads, body angles, overlaps and rear row
   need restaging. See `.local/v2/plus/unresolved.jpg`.
2. Take the farmer's reach at 1555 through U06. Refine the child and
   sweet at 1736–1803 and donor and basket at 1845–1904 in U07. Preserve
   the existing shared contacts at 1785 and 1853, the bow and bandaged
   torso. Recheck the helper and elder at 2024 in U08, the retreat at
   2555 in U09, the listeners around both disguises in U10 and the other
   village groups. Vary gaze, feet, weight, silhouette and timing.
3. The maintainer accepted the four A lines as the model for the whole
   film. Add the 148 remaining distinct characters to `script.py`,
   including their optical settings. A line changes
   hand automatically once it has full coverage. Proof all 36 lines, the
   long cue 24, fades, English clearance and the title. Compare the ten
   identical V1 lines again with `uv run xcm v2 progress --lettering`.
4. Keep before and after motion proofs, update the twelve-unit comparison
   and review the full preview with sound. Commit the work and update
   this handoff for C. No new brief is needed.

### Nian retake · current local preview

- Start with `.local/v2/retake/Nian-Retake.mp4`. The 111.4 s cut keeps
  the 1280 × 540 preview format, stereo score, subtitles and title.
  `Nian-Review.mp4` stacks the reference, A+ and the retake at speed with
  sound over 1598–2009 and 3185–3239. `Nian-Detail.mp4` shows the four
  actions left to right in the same order at quarter speed, without audio.
  `details.jpg` collects six matched crops. `full/` holds 16 stills at
  2560 × 1080. All footage, plots, reports and comparisons stay local.
- `f9b56df` gives U07 one continuous turn through the waking profile.
  It separates blinking from the hair and changes the two reaches.
  Keep the wrist targets at 1785 and 1853 when redrawing the child and
  bearer. The bearer still faces the camera during the offer and switches
  to a wave at 1853. Check his blocking against the reference in B.
  `d6ed50b` steadies the U12 portrait at 3220 and brings the shoulder
  forward for the dive. See the [retake measurements](docs/v2/pass-a-plus.md#nian-retake).
- For recovery in PowerShell set `$env:PYTHONPATH='.local/v2/plus'`.
  Run `uv run python .local/v2/plus/run.py ../retake U07 U12`. In
  `.local/v2/retake/` the local `join.py` checks all reel hashes and
  combines these units with eleven unchanged A+ reels. Run `projection.py
  review sound hashes movie compare`, `full.py`, `detail.py`, `step.py`
  and `audit.py` as separate scripts from the repository root. Use a new
  folder and update paths before beginning B. Keep both local baselines.
- Verified resume for both units, 79 tests, all 3342 full preview and 467
  comparison timestamps at playback speed, 716 slow review frames, three
  audio windows per scored file with zero sample lag, 2656 identical video
  packets outside U07 and U12, and all six frozen delivery hashes. The
  current story report is `.local/v2/retake/assembled/frames.csv`.

### Completed A+ · previous local preview

- `.local/v2/plus/Nian-Plus.mp4` is the earlier 111.4 s review. It has
  3342 frames at 1280 × 540, 30 fps and stereo AAC from the existing
  48 kHz score. `A.mp4` is the matched preview at `f2ac394`. The last
  drawing change is `3d6f738`. No delivery files were replaced.
- In that folder, `Nian-Review.mp4` stacks reference, A and A+ with
  synchronized music for 1081–1217, 1598–2652, 2794–2862 and 3122–3312
  inclusive. `Nian-Turn.mp4` shows the centre of the same three pictures
  left to right at one sixth speed over 2288–2331. `match-*.jpg` retains
  full-width comparisons. `full/` holds 16 final-size stills.
- Changes cover U04, U05 and U07–U12. Start the standing review at
  1746 and the head turn at 2311. The belt and wrists now fall 174
  and 273 field units below the bridge. The first turn delays the hair,
  then the far eye disappears behind the bridge. The beast and flight work
  planned for C has had its first full pass. See the
  [review by unit and beat](docs/v2/pass-a-plus.md).
- For recovery, `a-src/` and `a-reels/` hold the earlier program and
  previews. `new/` holds the eight replacement units. The working cut
  reuses unchanged U01–U03, U06 and U13. `run.py` directs preview writes
  into that local tree. `join.py` checks each checksum and assembles the
  preview. `projection.py` makes the matched reel and `slow.py` the turn.
  Keep the reference and local scripts out of Git. No fresh clone needs
  them to render the program. Use the normal production rebuild in C.
- Compare with `uv run xcm v2 progress --report .local/v2/plus/base`
  and `uv run xcm v2 progress --report .local/v2/plus/assembled`.
  Story SSIM rose from 0.47606 to 0.48286, Nian from 0.46600 to 0.48317,
  ensemble from 0.41794 to 0.42556 and acting from 0.43989 to 0.45187.
  The healing close-up at 2130–2222 reached 0.68874. The turn at
  2311–2321 reached 0.40205 and 3.8963 px. The clasp at 2304–2310 lost
  SSIM, as did U04, U11 and U12 by small amounts. The locks remain
  heavier than the study. Treat the table below as final-size targets.
- All six forehead checks passed, including 1129. The assembled decode
  matched the unit scores. Timed decode and three audio windows per
  scored preview found no frame or sample offset. The six frozen file
  hashes match. Frozen sync, doctor, 74 tests, D preview, resume and
  progress passed. These are preview checks. Do a full listening pass,
  export and independent rebuild for the release candidate.

### Earlier A · portrait and lettering pilot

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
  of six mark samples passed. The beast at 1129 was high in A. The four
  lines' aspect and ink errors fell to 2.51% and 3.74%. On all ten lines
  the errors are 5.95% and 11.84%. A+ keeps the four pilot lines.
- A+ revisited the iris, ink strikes, wrist, hair, turn and beast.
  Retain the A timing for the blink and fist closure. Review these
  transitions again with the surrounding scenes during integration.
- `uv sync --frozen`, `uv run xcm doctor`, 69 tests, D and U08 previews,
  resume, progress and the lettering proof passed. The six frozen V2
  delivery hashes still match. No V1 paths, final reels or exports were
  replaced. The original 13 final signatures describe the frozen code.
  Do not export against them as if they contained the refinements. Use the build and
  archiving steps below only when assembling the candidate in C.

### Remaining production budget

Plan for **two more art sessions and one final review at most**. Combine C and D
if the work is ready. The shares estimate creative effort, excluding unattended
render time. One cold production build took 65 minutes. Allow roughly two
such builds for final delivery and independent verification.

| Session | Effort | Main work and exit evidence |
| --- | ---: | --- |
| B · next | 30% | U03, U06–U10 and village extras. Fix supporting actors, contacts and crowd acting. Finish and proof all 174 Chinese characters across 36 cues. |
| C | 25% | Finish the opening, skeletons, Sha, environments and effects including the firework at 2966. Recheck animal motion, turns, landings and flight in context. Integrate all twelve story units and produce a complete candidate. |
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
