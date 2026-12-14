# Pass B · Supporting performances and lettering

[Shot list](production.md) · [Nian retake](pass-a-plus.md#nian-retake) · [Refinement brief](../plans/v2-refinement.md) · [Review method](reproduction.md)

This review records the first B preview. See [B+](pass-b-plus.md) for
the subsequent changes to the performances and closing title.

A crowd can tell the next part of the story. At 1845 the man with the
basket has his back to us. His sleeve comes in front of Nian's open palm.
Eight frames later he is already waving and her hands are underneath the
basket. The change of view tells us the weight has passed to her. Watch
his hand, the rim and her shoulders before judging either face in isolation.

The source clock is used throughout. Subtract 100 for a frame in the cut.
The reference supplied for this study guided poses, screen positions,
colour, overlap and the timing of cuts. All the outlines, washes, optical
settings and motion keys are editable Python. A [normal build](reproduction.md)
needs no comparison footage, V1 data, production reports or installed fonts.
The preview retains the existing edit, English translations, synthesized
score and title. It remains a private review copy.

## Following the cast

- **U03, 510–788.** In [the wide shot](../../xcm/v2/shots/battle.py)
  the riders cross a pale gap. Closer to the camera the two
  [faces](../../xcm/v2/characters/clans.py) differ in profile, age, paint
  and beard. Separate approaches bring the eyes to either side of the
  raised hands. The rear group stays visible through the gap at 622.
  The body turns before the cloth settles at 656. Follow the figure on
  the ground through the kneel at 720 and the pullback. The distant
  silhouettes and some cloth edges remain simpler than the study.
- **U06, 1478–1573.** The [two runners](../../xcm/v2/characters/pond.py)
  crest on different steps. The lifted foot changes the knee, ankle
  and body height. A change of view is hidden under an eyelid. At 1555
  the farmer's outstretched hand overlaps his cuff, the face sits inside
  the hat and the flower loses focus. The long shot still approximates
  the foot plants as the figures approach.
- **U07, 1719–2009.** The [children](../../xcm/v2/characters/sweets.py)
  have separate entrances and profiles. One skewer changes hands at
  1785. The [bearer](../../xcm/v2/characters/bearer.py) turns away from
  the camera for the offer. His basket meets the same tilted rim and
  scale that guide Nian's hands at 1853. The abrupt cut to the wave is
  intentional. Each of the two short dissolves includes the entire incoming
  scene. The [visitors](../../xcm/v2/characters/donors.py) then arrive in
  sequence. The [load](../../xcm/v2/characters/parcels.py) grows until
  it hides the face. Secondary gifts still use held poses and cuts.
  The two primary handoffs have [contact tests](../../tests/v2/test_donors.py).
- **U08, 2010–2093.** The grandmother returns in
  [the helper's arms](../../xcm/v2/characters/care.py). Fingers seen
  between the lapel and sleeve belong to the arm behind her. The near
  hand cups the outside of the elbow. A carrier, children and the groups
  along the [far path](../../xcm/v2/characters/hamlet.py) share the village
  pan. Their reflections soften together under the rising light.
- **U09, 2359–2471 and 2548–2580.** The
  [families](../../xcm/v2/characters/fugitives.py) turn towards the
  approaching shape, then run. Each adult and child in the side view
  share a hand position. A separate placement of the beast leaves
  room for the last runner. [Seven people](../../xcm/v2/characters/retreat.py)
  lean, brace and recoil at different times. In the gust a short outward
  camera exposure carries the foreground sleeves farther than the centre
  of the face. Several figures are occluded. Count their tracks across
  the shot to follow each reaction.
- **U10, 2581–2746.** In [the whisper](../../xcm/v2/characters/rumour.py)
  the first speaker is in profile. The second has two visible eyes under
  a pink headscarf. The pan holds at 2628–2629. The scholar's dark shoulder
  stays in the left foreground as the camera settles. The listeners exchange
  glances, then the group handles red paper. In [the gathering](../../xcm/v2/characters/reunion.py)
  each sleeve ends at a grip. The letters follow the curve between two
  grips. A rose wash rises across the faces and yellow strokes carry the
  eye up into U11. The inscriptions are authored for the scene. Their
  overlap and brief exposure limit how much can be read at speed.

## One hand for all 36 cues

The 26 pilot characters gained 148 companions. All 174 have individual
advances, vertical offsets and angles. A further 19 supply the scrolls.
See [the pen guide](sound.md) to edit pressure and spacing. Proofing
caught ambiguous strokes in 已, 暗, 新 and the inscription 季. Both
the large title and the seal retain the display hand.

At 2560 × 1080, cue 24 has the widest Chinese line, 1503 pixels. It
also has the smallest clear gap between languages, 28 rows. These
measurements use the centre exposure of each cue on black with a
threshold of 128. The tests also cover fades, ink bounds and the lower
placement at the end of the reflection. The local review includes a
plain proof and crops of every cue from the encoded film.

The ten identical V1 lines correspond to V2 cues 1, 2, 3, 10, 11 and
32–36. Mean absolute relative differences in aspect and ink fraction
went from 5.95% and 11.84% after A to **1.87% and 4.85%**. The largest
individual differences were 3.75% and 8.59%. The targets of 4% and 8%
apply to the means. These tests describe the line as a whole. They
cannot detect a missing stroke.

## Matched previews

Both pictures were decoded from the respective 1280 × 540 review movies.
The reference stayed fixed. The same 640 × 184 luma crop covers source
rows 48 through 415. It includes scenery, light and camera movement and
excludes the subtitle band. Larger SSIM and smaller clipped edge distance
are better. A change in the burn-in may also change a compressed block
above it. Tiny differences outside the six revised units have little
interpretive value. Results describe this preview, with final-size
acceptance still open.

| Window | Frames | Retake SSIM | B SSIM | Retake edge px | B edge px |
| --- | ---: | ---: | ---: | ---: | ---: |
| Story | 3240 | 0.48332 | 0.49939 | 6.8100 | 6.6091 |
| Nian | 801 | 0.48345 | 0.48858 | 6.6146 | 6.4843 |
| Ensemble | 953 | 0.42690 | 0.47725 | 6.0202 | 5.4487 |
| Acting | 1754 | 0.45272 | 0.48242 | 6.2917 | 5.9216 |

The acting window cleared the 6 px edge objective and the Nian window
cleared 0.48 SSIM. The ensemble is 0.00275 below 0.48. Acting and
story remain below 0.50. The 0.60–0.80 aspiration is still distant for
most of these performances.

### Across the twelve story units

| Unit | Source frames inclusive | Retake SSIM | B SSIM | Retake edge px | B edge px |
| --- | --- | ---: | ---: | ---: | ---: |
| U01 | 100–339 | 0.34628 | 0.34628 | 6.3607 | 6.3607 |
| U02 | 340–509 | 0.57165 | 0.57164 | 8.4877 | 8.4853 |
| U03 | 510–788 | 0.42309 | 0.45963 | 6.1051 | 5.4046 |
| U04 | 789–1123 | 0.36137 | 0.36134 | 6.8610 | 6.8595 |
| U05 | 1124–1279 | 0.66267 | 0.66271 | 7.6057 | 7.5964 |
| U06 | 1280–1597 | 0.64071 | 0.65226 | 6.2562 | 6.1215 |
| U07 | 1598–2009 | 0.42617 | 0.47493 | 5.5548 | 5.3365 |
| U08 | 2010–2314 | 0.51286 | 0.52466 | 5.5830 | 5.2921 |
| U09 | 2315–2580 | 0.39327 | 0.39515 | 7.2170 | 7.1563 |
| U10 | 2581–2746 | 0.39392 | 0.47842 | 6.8763 | 5.5720 |
| U11 | 2747–3065 | 0.55325 | 0.55325 | 8.2060 | 8.2064 |
| U12 | 3066–3339 | 0.58740 | 0.58741 | 8.2010 | 8.2033 |

### Selected passages

| Action | Source frames inclusive | Retake SSIM | B SSIM | Retake edge px | B edge px |
| --- | --- | ---: | ---: | ---: | ---: |
| Approach | 510–557 | 0.43756 | 0.49943 | 7.4496 | 6.0399 |
| Riders | 558–583 | 0.32276 | 0.34614 | 5.1767 | 4.9597 |
| Close exchange | 584–631 | 0.12925 | 0.18888 | 4.6478 | 4.2804 |
| Overlap | 620–625 | 0.10533 | 0.17754 | 4.7596 | 4.3005 |
| Turn | 632–669 | 0.34934 | 0.42267 | 6.6951 | 5.8008 |
| Kneel and pullback | 670–788 | 0.58124 | 0.58939 | 6.1651 | 5.5726 |
| Two runners | 1478–1530 | 0.57510 | 0.57604 | 6.5760 | 6.4342 |
| Reach | 1531–1573 | 0.40324 | 0.48747 | 5.9393 | 5.1179 |
| Waking | 1598–1718 | 0.48515 | 0.48515 | 5.6331 | 5.6333 |
| Sweet | 1719–1821 | 0.33546 | 0.38086 | 4.6673 | 4.9712 |
| Basket | 1822–1888 | 0.36012 | 0.43994 | 5.8119 | 5.0674 |
| Later gifts | 1889–2009 | 0.48098 | 0.56418 | 6.0895 | 5.4999 |
| Village in reflection | 2010–2093 | 0.31421 | 0.35659 | 5.6063 | 4.5631 |
| Pullback | 2094–2116 | 0.48086 | 0.48303 | 5.8045 | 5.7566 |
| Valley | 2359–2410 | 0.32519 | 0.33851 | 6.1519 | 5.9688 |
| Chase | 2411–2471 | 0.50080 | 0.49875 | 8.2394 | 8.2973 |
| Recoil | 2548–2580 | 0.27430 | 0.27237 | 5.7396 | 5.4296 |
| First reaction | 2581–2595 | 0.47837 | 0.58503 | 8.1169 | 6.8290 |
| Whispers | 2596–2652 | 0.31486 | 0.41694 | 7.1140 | 5.6164 |
| Glances | 2655–2678 | 0.41098 | 0.57007 | 7.9961 | 5.8654 |
| Paper | 2679–2696 | 0.38030 | 0.38148 | 6.8591 | 6.1195 |
| Scrolls | 2697–2746 | 0.45727 | 0.50646 | 5.6711 | 4.8235 |

### What still needs attention

- The close overlap at 620–625 improves, but its dense edges, the high
  arm and the framing still differ markedly. Compare 607, 622, 647 and
  685 before revisiting the wider staging. The difference at 685 includes
  the angle of the standing torso and the sweep of the cloak.
- At 1719 the courtyard and child appear immediately. The old white fade
  scored better there. The new entrance follows the cut in the study.
  The sweet sequence gains SSIM but has a larger edge error. Check the
  door, branches and hair as well as the hands. At 1930 Nian bows less
  deeply than in the study.
- The side chase and recoil still lose some SSIM. Inspect 2446 and 2552
  with the moving background, muzzle, near shoulders and gust visible.
  The outline of the beast is larger and cleaner than in the source.
  The most negative single change is at 2696. Keep the people working on
  the red paper through that frame. The earlier cut showed the raised
  scrolls one frame too soon.
- The largest absolute misses include the opening near 185, the flash
  at 2226 and the firework around 2966. Recheck their timing, light
  and negative space in C. Keep matched contact frames alongside those
  global comparisons.

## Review material

The local review contains a 111.4 s preview, a 36.23 s scored comparison,
a 43.2 s silent quarter-speed detail study and 32 selected 2560 × 1080
stills. The comparison covers 510–789, 1478–1574, 1718–2109, 2355–2471
and 2547–2747 inclusive. In each comparison the order is reference,
Nian retake and B. The [handoff](../../HANDOFF.md) lists recovery paths.
Only the editable program and notes belong in this repository.
