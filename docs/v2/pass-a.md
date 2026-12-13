# Pass A · The healing light and four lines of brush lettering

[Refinement brief](../plans/v2-refinement.md) · [Actor controls](animation.md) · [Pen controls](sound.md)

This is a preview review on the source clock. The delivery under the
`film-v2.0` tag remains the comparison cut. No full movie was exported in A.

## From looking to acting

The village contracts into the left side of the portrait. The reflection
clears the eye at 2109, with the camera still moving. In the earlier drawing
the head reached its resting position too early and the gaze turned into
a smile while the hand was already closed. The new drawing holds the eyes
open through 2162, bows on 2163, and looks down at the light at 2184. An open
hand catches the light before the wrist drops and returns with a closed fist.
The smile lands with the grip at 2219. The raised fist stays in view through
2258, then the head bows again. Open palms rise at 2270 and join at 2304.

These are approximate observations from the supplied study, in a 1280 × 540
field. Head width spans the cheeks at eye height, excluding ears and hair.
The chin and mark rows refer to the bottom of the jaw and centre of the red
paint. The other measurements describe the visible silhouette. Glare,
occlusion and the edge of the picture limit what can be measured.

| Frame | Eye line and head | Jaw, mark and neck | Shoulder and hand |
| --- | --- | --- | --- |
| 2099 | One iris near (610, 257), about 450 across | Outside the field | Outside the field |
| 2116 | y 260, roughly 350 wide | Chin 472, mark 156, neck about 145 wide | Tips of the shoulder pieces near y 480. Hands below frame |
| 2154 | y 260, roughly 200 wide | Chin 386, mark 198, neck about 85 wide | Shoulder tips about 425 apart near y 390. Hands below frame |
| 2194 | Eyes looking down around y 267, about 200 wide | Chin 386. Glare across the paint and collar | Open fingers reach y 380–445 above a wrist near (510, 515) |
| 2226 | Lowered eyes near y 274, about 200 wide | Chin 390, mark 209, neck about 80 wide | Foreground ink crosses the shoulders. Knuckles near y 390–425, cuff near (490, 485) |
| 2254 | Eyes near y 255, about 205 wide | Chin 377, mark 185, neck about 85 wide | Shoulder tips around y 390. Knuckles y 345–385, wrist near (470, 445) |

The drawing uses a shared head, independently timed controls and authored
brush paths. None of these review tables or images are read at render time.

## Matched previews

Both programs rendered silent 1280 × 540 H.264 previews with the same
encoder and paper settings. The local verification clone at `c233d3e` has
the same drawing code as `film-v2.0`. Each preview was decoded and compared
with the matching source exposures using the [standard crop](reproduction.md#optional-private-comparison).
The two D values here use the corresponding frames of the U08 encodes.
A separate D encode produced 0.63852 and 5.5816 px. A different first
keyframe can change the compression slightly.

| Inclusive source frames | Count | SSIM before | SSIM A | Edge before (px) | Edge A (px) |
| --- | ---: | ---: | ---: | ---: | ---: |
| U08 · 2010–2314 | 305 | 0.46281 | 0.50449 | 6.2343 | 5.6425 |
| Pullback through release · 2090–2261 | 172 | 0.52923 | 0.59428 | 6.5616 | 5.7005 |
| D · 2109–2234 | 126 | 0.56233 | 0.63851 | 6.4091 | 5.5914 |

The frozen 1080-line viewing copy measured 0.45715 and 6.2137 px for U08.
Effects and scenery influence both measures. These overlapping intervals
do not establish an improvement for all 1754 acting frames or the whole film.

The [forehead check](reproduction.md#spot-checks-of-framing) passed on both
axes in five of six samples. The values below are horizontal and vertical
offsets as percentages of the field, using 960 × 405 proof images. The
four U08 samples and the radiant close-up use encoded previews. The unchanged
beast at 1129 uses a full-size drawing. Repeat on the assembled release.

| Frame | Horizontal | Vertical |
| --- | ---: | ---: |
| 1129 | +0.13% | −4.71% |
| 2116 | −0.09% | −0.16% |
| 2154 | −0.09% | +0.11% |
| 2254 | −0.11% | −0.93% |
| 2300 | −0.16% | +0.12% |
| 3214 | −0.31% | −0.39% |

### Open issues

The first test exposed lost finger separations and detached lid paint. The
second restored the knuckles and the closed lash. The impact now interrupts
the light on the two intended frames, but the first dark fan spreads too far
right. At 2225 SSIM fell from 0.38659 in the frozen viewing copy to 0.17683.
The edge of the iris also arrives too cleanly at 2094–2098. The hair still
groups into broad ribbons at the turn. The profile view in the waking shot
needs the torso and bandaged arms to follow it. The radiant head now shares
the portrait, while the flying body still needs its own foreshortening pass.

## Chinese pen

All 26 distinct characters in cues 1, 2, 3 and 10 have new centre lines.
The other 32 cues keep their original hand. The pilot was reviewed as white
silhouettes and in bilingual frames at delivery and reduced size. The title
and seal at 3390 produced identical RGB pixels in both programs.

| Mean absolute relative error against identical V1 lines | Aspect before | Aspect A | Ink before | Ink A |
| --- | ---: | ---: | ---: | ---: |
| Four pilot lines | 7.04% | 2.51% | 20.03% | 3.74% |
| All ten common lines | 7.76% | 5.95% | 18.36% | 11.84% |

The [line measurements](../plans/v2-refinement.md#how-to-measure-progress)
describe bounding boxes and ink coverage. They cannot assess stroke order,
balance or readability. Cue 1 still has about 8.6% less ink coverage than
V1. The ends of the new strokes are smoother than the fitted shapes. Check
the four dots of 煞 and the small counters in 兽 during the remaining proof.
