# V2 performance and lettering passes

[Handoff and targets](../../HANDOFF.md) · [Source clock](../v2/production.md) · [Reproduction](../v2/reproduction.md) · [Initial plan](v2.md)

The public program can rebuild the film without the source clip. The maintainer
wants the people, animals and calligraphy to hold up in close-up before
publishing the movie. Keep the approved V1
production, current cut and their tags intact.

## Progress · 2026-12-16

[Pass B](../v2/pass-b.md) covers the supporting performances, village
groups, inscriptions and all 36 bilingual cues. Compare its preview to
the Nian retake. [B+](../v2/pass-b-plus.md) follows up on the closing
title and stamp, the first crowd, the pond and hand gestures through
the dive. [C](../v2/pass-c.md) uses B+ as its comparison cut. It covers
the opening currents, skeletons, vegetation, Sha, the ruined city,
Nian's beast forms, the profile from waking through the gifts and the
flight into the final light. [C+](../v2/pass-c-plus.md) revisits the
profile and hair, the change of view at 2339, the raised muzzle and the
legs from the fall through the chase. [D](../v2/pass-d.md) carries a
pressure-sensitive brush through the cut, revisits the exchanges and
chase, and checks the mist, fire and light against C+. The story reaches
0.50394 SSIM. The acting window reaches 0.48526 against a goal of 0.50.
The maintainer accepted the overall direction and asked for a final
adjustment to the face and the reverse of the head. See the
[final cut](../v2/final.md) for the results. The checklists below
describe the original brief.

## Scope update · 2026-12-14

The maintainer extended A to cover Nian throughout the film. [A+](../v2/pass-a-plus.md)
includes the beast, disguises, ascent and flight originally scheduled for C.
The pilot hand is accepted as the model for every Chinese cue. B starts with
the supporting cast and crowds across the cut, then finishes the lettering.
Keep the A+ contacts when redrawing the donors. Use C for the remaining
figures, scenery and effects, continuity across all twelve story units and
the complete candidate. Revisit the animal and flight checklist below during
integration. The frozen cut and the approval process stay in place.

Use each session for substantial work across all appearances of its subjects.
Start with a short test, carry successful changes through the film and leave
time to inspect the assembled result. Review both the weakest frames and
the joins between scenes. Aim for 0.60–0.80 SSIM where achievable with the
same exposure timing and crop. Report the fixed windows and entire story
alongside any selected detail. Keep the final acceptance targets in the
[handoff](../../HANDOFF.md) separate from this aspiration.

## A · Start with the human face and the pen

### Performance

Use source frames throughout. Start at 2090 so the camera motion into the eye
is visible. Study D alone starts too late for that transition. Play the
first proof through 2261 so the audience can see the change from pain through
surprise to resolve.

1. Compare 2099, 2116, 2154, 2194, 2226 and 2254 to the local reference.
   Record head width, jaw, eye line, forehead mark, neck, shoulders, wrist
   and fingertips relative to the head. Keep sparse pose keys and separate
   camera scale from posture. Design front, three-quarter and profile views.
2. In [Nian](../../xcm/v2/characters/nian.py) refine eyelids wrapping the eye,
   iris direction, brow compression, cheek, jaw, ears and mouth corners.
   Make the pupil pullback join the portrait without an eye-size jump.
   Change the expression through the eyes before the head settles.
3. Stage the fist from the torso through the shoulder, elbow and wrist.
   Track the thumb and the curl of individual fingers. Preserve forearm
   volume and the attachment of cuffs. Let cloth tension follow the pose.
   Anchor hair roots to the skull and delay overlapping locks according to
   their length. Break up uniform contour widths and use dry edges selectively.
4. Direct the acting in [power.py](../../xcm/v2/shots/power.py). Use arcs,
   uneven spacing, intentional holds and follow-through. Inspect frames on
   both sides of every pose switch. Reuse the approved model for the waking
   and flight shots while retaining distinct expressions and angles.

One owner can edit Nian and her camera direction while another works on the
pen. An additional reviewer can mark proportions and contact failures against
the study. Keep processor-intensive previews and exports sequential.

### Chinese lettering

Look at the ten identical lines on the private sheet. The left column is
V1, the right is V2. Compare the shape of 混, the weight of 煞, the stacked
parts of 兽 and the long sweep in 之. V1 uses locally fitted shapes.
The current [waypoints](../../xcm/v2/lettering/han.py) and
[nib](../../xcm/v2/lettering/brush.py) use a small grid, perturbed vertices,
segmented tapers and repeated circular joins.

- Start with cues 1, 2, 3 and 10. Draw the characters by hand in code with
  higher precision, curved centre lines, optical balance and distinct
  component proportions. Give individual strokes a brush angle, pressure
  curve and entry, turn, pause and release. Reserve split bristles for
  deliberate dry marks. Keep counters open at playback size.
- Compare plain white silhouettes before adding shadow or grain. Review the
  complete line for baseline, density, spacing and rhythm. Then examine the
  bilingual burn-in over paper, smoke, faces and flashes at full size and
  reduced playback size. Check the [title](../../xcm/v2/lettering/card.py)
  separately because it also calls the pen.
- Use the source and V1 as private visual guides. Author all public glyphs
  independently. Do not serialize fitted V1 contours, install a required
  system font or read private files from the renderer.

**Exit A** with the four pilot lines, a revised acting test and matched
before/after proofs. Check the adjacent shots using the same interfaces.
List unresolved model or pen issues in the handoff before starting B.

## B · Supporting cast, interactions and the full text

- [Battle](../../xcm/v2/shots/battle.py), U03. At 582, 622, 656 and 720
  check body mass, opposing lines of action, grip, gaze, balance and the
  kneeling pose. Let every supporting foot stay planted until the weight
  transfers. Stage movement through the hips and shoulders.
- [Lotus](../../xcm/v2/shots/lotus.py) and [village](../../xcm/v2/shots/village.py),
  U06, U07 and U10. Refine the farmer's reaching hand, the child offering
  sweets and the basket exchange. Show the hand approaching, taking weight
  and releasing. Put the prop and both hands in the same coordinates during
  contact. Follow the reference's direction of entry and gaze.
- Give neighbours individual ages, head shapes, hands, hairlines, sleeves
  and posture. Vary the timing of the whisper and reaction. At 2629 check
  who is speaking, who is listening and whose face overlaps the next body.
  Carry the models into the elder and helper at 2024 and the seven retreating
  figures at 2555. Coordinate ownership of `power.py`.
- Finish the 81 shared and 93 additional characters using the A pen. Compare
  V2 cues 1, 2, 3, 10, 11 and 32–36 against V1. Check every other cue with
  the same radical conventions. Proof all 36 lines, including the long cue
  24, punctuation, English clearance, fades and end card.

**Exit B** with at-speed proofs of the exchanges and crowd reaction, a full
lettering sheet, and no known missing, incorrect or clipped characters.
Carry unresolved action beats into C.

## C · Beast movement and the assembled candidate

Study U05 at 1129–1217, U09 at 2315–2580 and the U11 retreat. Establish
spine, shoulder blades, hips, paws, jaw and the weight of the mane in several
views. Animate compression before the jump, extension, landing and recovery.
Check 2326, 2349, 2397, 2525 and 2563 for continuity of the human-to-animal
turn, silhouette and depth. Keep the face visible through the impact cloud
when the reference does. In U12 match the transition from 3155 into the
radiant close-ups at 3188 and 3214, then the body twist and foreshortening
in flight at 3250.

Review every remaining figure, including the opening scroll, skeletons and
Sha. Adjust scenery, paint and light where they obscure a pose or disrupt
a transition. Finish a complete candidate, regenerate the private comparison
and review the weakest scenes alongside the baseline. Combine C and D if
the candidate meets the targets and the final checks fit the session.

## D · Final decision

Make one focused pass on the largest remaining visible defects. Validate
the encoded movie and master, listen for sync and peaks, check 36 bilingual
cues and repeat the offline reconstruction in a fresh checkout. Record the
new results and remaining discrepancies. Preserve the best candidate for
the maintainer. Movie distribution needs a separate decision.

## How to measure progress

Run from the production repository. All comparisons are local. The first
command reads a frozen report. The second draws current Chinese text over
black and pairs it with private V1 ink. Neither command rebuilds the film.

```sh
uv run xcm v2 progress --report .local/v2/film-v2.0/report
uv run xcm v2 progress --lettering
uv run xcm v2 render --shot D --quality preview
```

For a finished candidate with its own archived outputs, refresh the frame
measurements before scoring. The default command only reads the last CSV.

```sh
uv run xcm v2 compare --input xcm-v2.MP4
uv run xcm v2 progress
```

[The measurement code](../../xcm/v2/progress.py) uses half-open intervals.
Each exposure has equal weight. These are whole-picture windows over the
[same crop as V2](../v2/reproduction.md), including backgrounds and effects.

| Window | Source frames, end exclusive | Count |
| --- | --- | ---: |
| Nian | [1124,1217), [2010,2581), [3122,3259) | 801 |
| Ensemble | [510,789), [1478,1574), [1598,2010), [2581,2747) | 953 |
| Acting | Union of the two groups | 1754 |
| Story | [100,3340) | 3240 |

Raising acting SSIM from 0.42555 to 0.50 adds about 0.040 to the story mean
if the other frames stay constant. This gives an estimated 0.505 overall.
That is the basis of the 0.50 objective. It is a production target, with
no fixed mapping to what an audience perceives. Keep the crop, exposure
timing, comparison resolution and study fixed. Avoid smoothing detail or
altering holds to improve a score. The timing search found 37 of 108 peaks
within a frame. Inspect misses individually because dissimilar shapes can
also shift the minimum. Aim within one frame at the blink, handoffs, fist
closure, transformation and landing. Use the six published forehead-mark
checks to track framing.

The lettering review writes `.local/v2/lettering-review/pairs.png` and
`pairs.csv`. Each line is cropped to its ink bounds at a threshold of 128.
Compare width divided by height and the fraction of those bounds covered
by ink. For each measure take the mean of |V2 / V1 − 1| across ten lines.
The displayed height is normalized to 64 pixels without changing aspect.
Recheck the sampling band if placement changes. Neither number detects a
wrong stroke. Examine every character and its neighbours before accepting it.

### Review and resource limits

Keep a matched still and a short motion proof for each priority beat. Review
at normal speed, then step through contact frames. Record each issue as
resolved or open. Look for sliding feet, detached joints, discontinuous
scale, slipping props, jumping pupils, rigid locks, duplicated reactions
and text collisions. Retain a better-looking take even when a metric falls,
and report the trade-off. Iterate while a visible issue can be improved
within the session, allowing time for full-cut review. Use previews and
selected full-size stills until the candidate is assembled.

The current V2 commands write to `.local/v2/` and `output/v2/`. Archive the
baseline master before a new export. Keep V1 commands and assets untouched.
The lettering module contributes to every final reel signature, so changing
one character can invalidate every reel. Finish the pen before the full run.
Recheck free space before exporting or creating a fresh build. The production
machine had about 14 GiB free after A+ and the clean-build guide recommends
20 GiB. Preserve the signed production reels and both editions' masters.
Keep reports and the working films local. Update the handoff after each pass.
