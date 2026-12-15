# Pass C+ · Drawing Nian in the turn

[Previous pass](pass-c.md) · [Shot guide](production.md) · [Rebuild](reproduction.md)

At 2338 Nian faces us. At 2340 we can still see both eyes, though the
nose has moved well to the right. At 2342 only one eye remains visible.
These are three distinct drawings in a fraction of a second. To see
the middle pose, pause the viewing file at 74.67 seconds. The frame
numbers here follow the supplied study. Subtract 100 and divide by 30
to get seconds in the cut.

The private reference established the exposures, direction, silhouette
and overlaps. The curves, materials, guide points and poses below are
authored in Python. Only the local comparison needs the source movie.
This pass keeps the edit, score, captions and title.

## Follow the light from the forehead to the chin

Look at 1644 on the outward turn, 1650 just past profile, 1659 on the
return and 2319 just before the transformation. In
[the portrait](../../xcm/v2/characters/village_head.py) the cheek and
jaw still turn on elliptical sections. The forehead bows out above
the recessed root of the nose. The tip clears the cheek, the line pulls
back at the lips and rolls under the chin into a small throat shadow.
The relief fades again as the face turns away. The same control works
on the opposite side during [the clasp](../../xcm/v2/characters/turn.py).

In [silk.py](../../xcm/v2/characters/silk.py) one or two cubic curves
guide each lock. Their normals set the widths on either side. Dark ink
establishes the mass. A wide reflection and a narrower glint follow the
same bend, separated by fine dark strokes. The outer hairs can fan out
at the tip without moving the part. Watch the light travel over the
crown while the heavy locks behind the ear are still catching up.

## Read the mouth in depth

The [change](../../xcm/v2/shots/power.py) holds the three-quarter
drawing from 2339 through 2341. The foreshortened eye, nose, cheek
and far corner of the mouth have individual contours. The longer mane
trails behind in offset waves. Its dry streaks use seed 616. At 2342
the [profile](../../xcm/v2/characters/lion.py) takes over. The chin,
tongue and lower teeth swing around the hinge together.

In [dentition.py](../../xcm/v2/characters/dentition.py) each root has
a lateral position and a depth on a curved arch. As the head turns,
the near canine grows in projection and the far row recedes. Pitch
changes the height of each root according to its depth. The painter
works from back to front, shading the curved crowns and covering the
roots with the lip. The side and three-quarter drawings place those
same crowns by hand where they overlap the lip.

In [the roar](../../xcm/v2/characters/roar.py) the camera sees the
underside of the muzzle from 2366 through 2391. Follow the upper lip
as it passes across the tongue. The snout crosses centre between 2372
and 2373. The chest curls stay with the neck. At 2392 the head drops
and the teeth meet. The abrupt changes of scale and held drawings are
part of this edit. The projection describes individual features of a
drawn head, without a full three-dimensional skull or a simulated bite.

## Follow the forepaw into the shoulder

In [prowl.py](../../xcm/v2/characters/prowl.py) the near limbs, neck
and back first receive a common ink edge. A wash across the whole
figure covers the internal lines at the joints. Shorter strokes pick
out a turning shoulder, the bend of a hock and a weight-bearing wrist.
The far legs keep their own darker edge where the body crosses them.

[The movement](../../xcm/v2/characters/pounce.py) starts from the
ground. During the rear the hind paws have two fixed places in the
field. Their offsets from the pelvis change as it rises, then sinks
under the shoulders. At 2405 the feet leave at different heights.
During the landing the front contacts are transformed back into the
pitched body before drawing the legs. Inspect 2423, 2446 and 2462
for the change from bracing to pursuit and full extension.

## Compare the encoded cuts

Both cuts use 2560 × 1080 viewing files. The [comparison](../../xcm/v2/review.py)
takes the equivalent of source rows 48–415 at 640 × 184, omitting the
platform marks and the subtitle area. Higher luma SSIM means a closer
structural match. Lower edge distance means nearby contours align more
closely, in source pixels. Each row averages its frames against the
reference. The [fixed windows](../../xcm/v2/progress.py) overlap the
shorter examples. The ranges below include both endpoints.

| Window | Frames | C SSIM | C+ SSIM | C edge px | C+ edge px |
| --- | ---: | ---: | ---: | ---: | ---: |
| Story | 3240 | 0.50034 | 0.49958 | 6.3123 | 6.2919 |
| Nian | 801 | 0.48107 | 0.47796 | 6.2973 | 6.2538 |
| Ensemble | 953 | 0.48095 | 0.48096 | 5.1836 | 5.1516 |
| Acting | 1754 | 0.48100 | 0.47959 | 5.6922 | 5.6550 |
| Waking · 1618–1669 | 52 | 0.52451 | 0.52188 | 5.7176 | 5.6680 |
| Clasp · 2305–2321 | 17 | 0.38186 | 0.33619 | 3.8974 | 3.8029 |
| Three-quarter view · 2339–2341 | 3 | 0.17444 | 0.20937 | 4.7634 | 4.3160 |
| Roar · 2366–2391 | 26 | 0.30969 | 0.31346 | 5.6677 | 5.5927 |
| Chase · 2417–2469 | 53 | 0.46865 | 0.46949 | 7.1416 | 7.0774 |

The three frames around 2340 gained on both measures. The largest
SSIM loss came at 2306. The denser locks catch the light but take up
more of the paper, especially on either side of the crown. The story
is now just below 0.50. A contour score cannot show whether a strand
follows the head convincingly or a paw slips on landing. Use the
[hair](../../tests/v2/test_hair.py), [profile](../../tests/v2/test_head_turn.py),
[roar](../../tests/v2/test_roar.py) and [foot contact](../../tests/v2/test_beast.py)
checks alongside playback.

Of 108 high-change events, 63 matched within a frame, up from 62.
The search covers three frames each way. Changes in ink coverage can
shift the nearest match. The viewing file runs 3342 frames at 30 fps,
including the 102-frame end title. The score and three caption files
retain their earlier checksums. Six five-second downmix checks against
the WAV had zero sample lag.

## Carry into the final review

At 1646–1648 the near eye takes about two extra frames to disappear.
Feather the dark edge at the collar as the cheek turns away. Compare
the spread and spacing of the outer curls at 2304–2314, the crossing
ink at 2348 and the first silhouette of the dive at 2419. The face
appears earlier there than in the study. Check the held poses across
2404–2405 and 2461–2462 at speed. Preserve the contacts and the
three-quarter exposure while revisiting [the other C priorities](pass-c.md#priorities-for-d).
