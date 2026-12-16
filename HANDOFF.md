# Production handoff · 2026-12-16

## Start here next time

**The D candidate is ready for the maintainer's decision.** Read the
[D review](docs/v2/pass-d.md), [C+ comparison](docs/v2/pass-c-plus.md)
and [brief](docs/plans/v2-refinement.md). No automatic extra pass is planned.
The maintainer accepts a source-free reconstruction. Publication still
requires approval. Preserve the tags, approved masters and private inputs.
The original `film-v2.0` at `e1211c0` remains the baseline. Keep its
`output/v2/`, `.local/v2/reels/` and `.local/v2/film-v2.0/` intact.
Use another working directory for production commands. Report in Chinese,
write code and documentation in English and keep reference material private.

### Pass D · viewing copy and recovery

- Open `D:/XCM-Ink-V2-D/output/v2/XCM-Ink-V2.mp4` (383,983,305 bytes).
  SHA-256 `1eb57a7c60f9caa07c54442027b224bec92ff7b7ce11197e9919bba8ad97537b`.
  The same folder contains the FFV1 and PCM24 master (4,537,745,673 bytes),
  WAV and three subtitle files. The MP4 has 3342 frames at 30 fps,
  2560 × 1080 and 48 kHz stereo. The AAC measured −14.22 LUFS and
  −3.38 dBTP. The score retained the original 5,347,200 samples per channel.
- The D drawing code ends at `b7f776b`. `0a2d539` introduces the nib.
  Check 622, 1644, 2154 and 3252 at full size. Subtract 100 from a source
  frame and divide by 30 to find the corresponding time in the cut.
  The local pilots are in `.local/v2/d/` under `first/`, `second/`, `wash/`,
  `beast/`, `people/` and `pilot.mp4`. Keep all reference comparisons private.
- The working directory is `.local/v2/d/production/`. Its `output/`
  junction points to `D:/XCM-Ink-V2-D/output/`. Its `.local/v2/reels/`
  junction points to `E:/XCM-Ink-V2-D/.local/v2/reels/`. Verify the targets
  before using the local `.local/v2/d/production.ps1` from the project root.
  Running this script again replaces the D exports. Retain both drives.
  See `production/.local/v2/verification.json` and `production.log` under
  `.local/v2/d/`. The first build took 175 minutes through verification
  including a long pause in U12. Reported peak drawing memory was 228 MiB.
- See `Ink.jpg` for C+ and D at the same scale, `Changes.mp4` for 22
  excerpts at speed with music and `Motion.mp4` for 21 slower checks
  under `.local/v2/d/`. The study, C+ and D appear in that order.
  `joins.jpg`, `worst.jpg`, `cues-1.jpg` and `cues-2.jpg` cover all cuts,
  the weakest frame per story unit and all 36 bilingual cue midpoints.
  See `inspect.log`, `master.log`, `windows.log` and
  `production/.local/v2/report/index.html` for the underlying checks.
- The story reached 0.50394, Nian 0.49107 and ensemble 0.48037.
  **Acting reached 0.48526, short of the 0.50 goal.** Its mean edge
  distance is 5.5653 px. All six forehead marks are within 2%.
  D gains most at the dive and street reversal. Compare the regular
  opening currents, donor framing, scroll spacing and early paper rolls
  at 195, 1853, 2703 and 2760. Keep C+ available for that comparison.
- Ten V1 lines measured 1.9% mean aspect error and 4.9% mean ink fraction
  error. Both meet the brief. See `pen.log` and `lettering/pairs.png`.
  The WAV and subtitle files still match C+. Stereo blocks showed no
  offset between the score and AAC. See `playback.log` for the 3342-frame
  real-time decode and `check.log` for frame times and the comparison cut.
  The demo matched the previous MP4 exactly. Preview E rendered and
  resumed from its verified checkpoint.
- A [fresh offline clone](docs/v2/reproduction.md#independent-build-of-the-d-candidate)
  at `4b668d7` passed doctor, 139 tests, the full build and verification.
  See `clean/`, `rebuild.log` and `repro.log` under `.local/v2/d/`.
  After validating all 13 FFV1 reels, both master streams and the other
  five files, we reclaimed 9.04 GB by discarding just the duplicate
  lossless media under `XCM-Ink-V2-D-Rebuild`. Its manifests, MP4,
  WAV and subtitles remain. The primary D masters and reels are intact.
  To repeat the scratch build, use `.local/v2/d/production.ps1 -Rebuild`
  from the root with the same two drives mounted. This reuses the
  checkout at that commit. A later edit needs a new checkout.

### Pass C+ · previous full-size candidate

- Open `E:/XCM-Ink-V2-CP/output/v2/XCM-Ink-V2.mp4` (361,745,275 bytes).
  Its SHA-256 is
  `8e044961c70509fba07257565d720f6f551b7cf6478d894070bcd180e5ac909c`.
  The same folder has the FFV1 and PCM24 master, score and three subtitle
  files. Preserve this candidate, the previous C directory on D and the
  original release. The maintainer requested the code on GitHub and
  reserved film publication for after D.
- The drawing sources at `ee343ad` produced 3342 frames in an empty
  working directory on E. The build through verification took 74 minutes
  with a peak reported drawing process of 253 MiB. It used the project
  environment. D still needs a clean checkout. Allow a fresh volume with
  at least 17 GiB free before the full run. Free space after C+ was
  roughly 8.6 GiB on C, 11.4 on D and 10.6 on E.
- In the production directory see `.local/v2/verification.json`,
  `.local/v2/report/index.html` and `.local/v2/reels/`. All thirteen
  reel signatures and hashes passed. The score and subtitle hashes
  match the frozen cut. All files in the two earlier export sets passed
  their checksum checks. Six five-second AAC downmix comparisons had
  zero sample lag. The 48 kHz stereo viewing mix measured −14.22 LUFS
  and −3.38 dBTP. Full stereo listening remains for D.
- The [encoded comparison](docs/v2/pass-c-plus.md#compare-the-encoded-cuts)
  includes the unfavorable clasp result. Story SSIM slipped to 0.49958,
  acting to 0.47959. Their edge distances improved to 6.2919 and 5.6550
  source pixels. All six forehead checks were within 2% on each axis.
  Of 108 peak timing events, 63 matched within a frame.
- From the repository root, `.local/v2/cp/production.ps1` resumes and
  replaces the C+ builds on E. Keep that script for recovery only.
  `.local/v2/cp/verify.ps1` reads the three movies and rebuilds the
  private checks and comparisons. The optional lettering check needs
  the local V1 cues in the repository. Neither the source study nor
  private files are required to draw and score the film.
- In `.local/v2/cp/` see `Keyframes.jpg`, `full/` (44 encoded stills),
  `master.log`, `windows.log`, `check-metrics.log`, `cam.jpg`, `eff.jpg`
  and `trio.jpg`. The 84-frame E study passed preview render and resume.
  Frozen sync, doctor, the isolated demo and all 125 tests passed.
- In that same folder, `Motion.mp4` has 15 silent details in three
  columns, 1561 frames at 30 fps. `Changes.mp4` has seven full-field
  excerpts at normal speed with the score, 730 frames. Read the latter
  from top to bottom as reference, C and C+. Check `motion.log` and
  `check.log` for presentation times and audio offsets. The full cut
  passed the frame count and timestamp checks. The first paced decode
  with thumbnail analysis took 116.9 s on this machine. A second
  video-only decode without thumbnail analysis ran in 111.401 s.

### Pass C · full-size candidate and private review

- Open `D:/XCM-Ink-V2-C/output/v2/XCM-Ink-V2.mp4` (355,901,943 bytes).
  The FFV1 and PCM24 master, WAV, ASS and two SRTs are alongside it.
  The viewing file SHA-256 is
  `151e45c9d23d471266084c3dda90bd46f3a490bd4d1ce28872f23ee3267a3dd7`.
  Do not publish. The build used the project environment and an empty
  production directory. It took 76 minutes through verification. Peak
  drawing process memory reported by the renderer was 261 MiB. The D
  drive had 11.4 GiB left after comparison, C had 9.1 and E had 18.8.
  Find fresh space for D's independent checkout. Keep this candidate.
- In that working directory see `.local/v2/verification.json` and
  `.local/v2/report/index.html`. All thirteen final signatures and
  digests passed. WAV and subtitle hashes match the frozen cut.
  All six five-second downmix checks on the MP4 had zero sample lag.
  Spot listening included Sha, the transformation and the closing light.
  The full-size Story, Nian, Ensemble and Acting SSIM values are 0.50034,
  0.48107, 0.48095 and 0.48100. Acting edge distance is 5.6922 px.
  All six marks passed, and 62 of 108 automatic timing checks matched
  within one frame. Acting SSIM remains below target. See the
  [full-size comparison](docs/v2/pass-c.md#full-size-candidate).
- In the repository, `.local/v2/c/Motion.mp4` shows fifteen silent
  detail comparisons at half to fifth speed. Reference, B+ and C run
  left to right for 1914 frames or 63.8 s. All timestamps passed.
  See `proofs.jpg`, `full-size.jpg`, `full/` (36 encoded stills),
  `recheck.jpg` (the worst frame of each story unit) and `master.log`.
  With the preview environment below, run `motion.py` or `master.py`
  from that folder by path while keeping the repository as the working
  directory. Both scripts overwrite their own review files.

- The full-size run uses a separate working directory on D at
  `D:/XCM-Ink-V2-C/`. Its `.local/v2/reels/` holds stages for resume.
  From the repository root run `.local/v2/c/production.ps1` to resume
  the isolated build and compare the result. It checks the working
  directory and waits for the local `art-ready` marker. It replaces
  only the C candidate outputs. See `.local/v2/c/production.log`,
  `compare-final.log` and `final-metrics.log`. Always check free space.
- Both preview encodes passed paced decoding at 30 fps. Three five-second
  windows in each matched the score with zero sample lag. Spot listening
  covered the opening and ending. All six forehead marks were within 2%
  on each axis. The largest error was 1.14% vertically at 1129.
  All six baseline file hashes passed. See `check.log` and `identical.log`.
- `.local/v2/c/Nian-C.mp4` has all 3342 frames at 1280 × 540 with the
  original synthesized score. `Changes.mp4` stacks reference, B+ and C
  over nine passages with music, 1601 frames or 53.37 s. `live.jpg`,
  `joins.jpg`, `all-cues.jpg`, `match-*.jpg`, `unresolved.jpg` and the
  `head/`, `beast/` and `sha/` folders hold private checks. Keep
  `first/` and `second/` for the integrated edits before the retakes.
- `fab93a2`, `f241d35` and `5ad14f2` direct the opening, skeletons,
  grass and flowers. `0369d51`, `605ed8f`, `b581a13` and `c250cf6`
  cover the battlefield, separate smoke paths, Sha, the ruined city and
  the last ink and mane corrections. `8ef56c5`, `089855b`, `8958106`
  and `8c3563c` cover beast anatomy and motion, the small runner,
  fireworks and flight. `37ab2ce` projects the jaw and features from
  waking through the gifts and clasp. `96e8665` checks the ink and light.
- The preview Story, Nian, Ensemble and Acting windows reached 0.50769,
  0.48884, 0.48648 and 0.48756 SSIM. Acting edge distance was 5.7167 px.
  See the [C review](docs/v2/pass-c.md) for changes against B+.
  Run `uv run xcm v2 progress --report .local/v2/c/assembled --lettering`.
  The ten matching lines retained 1.9% aspect and 4.9% ink error.
- Frozen sync, doctor, 114 tests, the isolated demo, preview and resume
  of F passed. The 13 preview reels were rebuilt. The last pickup
  replaced U04 and U09. U01–U03, U05, U08 and U12 retain their earlier
  manifests because the broad source signatures also include changes
  outside their exposures. All 865 packets in U03, U06, U10 and U13
  and the complete AAC packet sequence and timestamps match B+.
  For recovery from the root, set `$env:PYTHONPATH='.local/v2/plus;.'`
  and run `uv run python .local/v2/c/units.py U01 U02 U03 U04 U05 U06 U07 U08 U09 U10 U11 U12 U13`.
  Then run `.local/v2/c/check.ps1` for the full preview and comparison.
  These recipes replace C review files. Preserve this version before D.

### Pass B+ · previous local preview

- Open `.local/v2/bp/Nian-B-Plus.mp4` for the 111.4 s edit with music.
  `Changes.mp4` shows reference, B and B+ from top to bottom across
  seven passages (1039 frames, 34.63 s). The last passage compares
  the V1 lettering at 774–875 to the new card at 3340–3441.
  `Hands.mp4` has the same order left to right, with 25 silent detail
  excerpts at half, third, quarter or fifth speed (1408 frames, 46.93 s).
  `full/` contains 32 delivery-size PNGs. See `live.jpg`, `full-size.jpg`,
  `match-*.jpg`, `miss.jpg`, `clans/late-*.jpg` and `pen/comparison.png`.
  Keep the review private. The maintainer requested the code push.
- `4f4bb16` carries the leaves into the two armies and stages the four
  close performers. `c9f3fc8` replaces the running cycle at the pond.
  `8bec643` follows the gifts, whispers and scrolls. `87108bc` updates
  Nian's fingers, sleeves and turn, the two foreground gusts and the
  dive. `b6b0176` draws the title and paw stamp. See the
  [B+ review](docs/v2/pass-b-plus.md) for the measured gains, losses
  and remaining hand poses. Keep 2566–2580 and 2697–2701 on their
  new exposures. Check the chase and ascent before making broad changes.
- Frozen sync, doctor, 95 tests, CLI preview and resume on U13 and
  D, progress and lettering passed. All 3240 separately painted
  caption layers matched B at preview size. Every AAC packet and
  timestamp matched B. Pacing checks covered 3342 and 1039 frames.
  All 1408 detail timestamps were checked. Three 5 s windows in each
  scored movie matched the score at zero sample lag. Spot listening
  covered the approach and the ending. Six frozen delivery hashes
  matched. The six forehead samples stayed within 1% on both axes.
- Run `uv run xcm v2 progress --report .local/v2/bp/assembled --lettering`.
  The Story, Nian, Ensemble and Acting windows reached 0.50249,
  0.48898, 0.48740 and 0.48812 SSIM. Compare with B below.
- For local recovery, `.local/v2/bp/Nian-B-Plus.txt` lists the reels.
  Nine changed units were rendered and verified. U01, U04, U05 and
  U11 came from `.local/v2/b/second/` with their original signatures.
  All 1050 packets in those units matched B. Removing a trailing blank
  line in the title file changed the broad source signature after
  assembly. The isolated U13 rebuild matched byte for byte. The original
  manifests are preserved. From the root set
  `$env:PYTHONPATH='.local/v2/plus;.'` and run
  `uv run python .local/v2/bp/pipeline.py` to refresh the nine units,
  assemble and check this review. This overwrites B+ review files.
  `gestures.py` in that folder rebuilds the detail reel. Start C
  in a fresh directory. Rebuild all units for delivery.

### Pass B · previous local preview

- Open `.local/v2/b/Nian-B.mp4`. The review is 111.4 s at 1280 × 540,
  30 fps with the existing synthesized stereo score. In the same folder,
  `Cast-Review.mp4` stacks reference, Nian retake and B with music over
  five ranges. `Cast-Detail.mp4` has the same order left to right across
  13 actions at quarter speed without audio. `Cast.jpg`, `full/`,
  `*-strip.jpg`, `match-*.jpg`, `dialogue.jpg`, `Lettering.png` and
  `cards.jpg` cover representative poses, 32 delivery-size stills, cuts
  and typography. Keep all of this material local.
- `4339cd7` restages the two clans. `facb934` completes 174 caption
  characters and adds 19 inscriptions-only glyphs. `c3cca5c` revises
  the pond and adds the character files to its reel signature.
  `5ffd034` covers the donors, two disguises, listeners and celebration.
  `373e63b` covers the reflected village, helpers, flight and recoil.
- Compare `uv run xcm v2 progress --report .local/v2/b/assembled --lettering`
  with the retake report below. Story, Nian, ensemble and acting SSIM
  reached 0.49939, 0.48858, 0.47725 and 0.48242. Acting edge distance
  reached 5.9216 px. The six mark samples all passed. Mean aspect and
  ink errors were 1.87% and 4.85% on ten identical V1 lines.
  See [B](docs/v2/pass-b.md) for losses, the 12-unit table and limits.
- Frozen sync, doctor, 89 tests, the public preview CLI, resume, progress
  and lettering passed. Timed decode checked 3342 and 1087 timestamps.
  The 1296 slow frames decoded in sequence. Three 5 s audio windows per
  scored movie had zero sample lag against the score. All 102 end-title
  video packets match the retake and the six frozen delivery hashes match.
  Audio excerpts were spot-checked. Final listening is still due.
- The local `first/` and `second/` preserve the two earlier B passes.
  After checking all 13 signatures on the second pass, the last art edit
  only affected U09 and U10. Their replacement reels live in
  `smoke/.local/v2/reels/`, alongside a byte-identical D check. The
  other 11 reels came from `second/` with their recorded signatures.
  All 2910 packets outside those two units matched the second pass.
  The broad character dependency invalidates old signatures in a fresh
  build. Never relabel the earlier reels as a current production build.
- For local recovery at this revision set `$env:PYTHONPATH='.local/v2/plus;.'`
  in PowerShell. From the root, `uv run python .local/v2/b/checks.py U09 U10 D`
  exercises the CLI in the isolated smoke folder. The local
  `uv run python .local/v2/b/finish.py` reconstructs this review using the
  archived inputs and overwrites the B review files. The log is `final.log`.
  Use a new directory for C. A fresh checkout only needs the documented
  public build to draw the film. The comparison tools need private material.

### Nian retake · previous local preview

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
  to a wave at 1853. B changed the offer to a rear view.
  `d6ed50b` steadies the U12 portrait at 3220 and brings the shoulder
  forward for the dive. See the [retake measurements](docs/v2/pass-a-plus.md#nian-retake).
- For recovery in PowerShell set `$env:PYTHONPATH='.local/v2/plus'`.
  Run `uv run python .local/v2/plus/run.py ../retake U07 U12`. In
  `.local/v2/retake/` the local `join.py` checks all reel hashes and
  combines these units with eleven unchanged A+ reels. Run `projection.py
  review sound hashes movie compare`, `full.py`, `detail.py`, `step.py`
  and `audit.py` as separate scripts from the repository root. Use a new
  folder and update paths before any new work. Keep both local baselines.
- Verified resume for both units, 79 tests, all 3342 full preview and 467
  comparison timestamps at playback speed, 716 slow review frames, three
  audio windows per scored file with zero sample lag, 2656 identical video
  packets outside U07 and U12, and all six frozen delivery hashes. The
  retake report is `.local/v2/retake/assembled/frames.csv`.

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

The planned A through D drawing passes are complete. Keep the earlier
editions and the current candidate available for comparison. Any further
art direction or distribution depends on the maintainer's decision.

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
  Its 81 distinct Han characters overlap V2. B now covers those and
  the other 93. Preserve the English translation, score, timing, aspect
  ratio and bilingual end credit through integration.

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
