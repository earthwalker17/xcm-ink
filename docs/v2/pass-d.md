# D · Pressure, movement and light

[C+](pass-c-plus.md) · [Drawing a stroke](animation.md#from-a-centre-line-to-a-brush-mark) · [Rebuild](reproduction.md)

Pause at 17.40 seconds on the white hair and painted face of the clan
leader. Trace the cheek past the moustache, then the rim of the shoulder.
At 51.47 seconds try the same thing on Nian's collar. In both shots the
width and the darkness of a single line change as it turns. At 105.07
seconds watch the edge of her armour roll away from the viewer.

The times above are in the viewing copy. The frame numbers below belong
to the supplied study. Subtract 100 and divide by 30 for playback seconds.
The study informed composition, timing, overlaps, light and the direction
of the brush. The drawing program reads the authored curves and seeds.
Only the private comparison reads the movie.

## A line in motion

One exposed drawing can carry three kinds of variation. Each shoulder
has a pose. Its outline has a pressure curve. Fine gaps between tufts
move with that curve. The last of these can be easy to miss at preview
size. Inspect the inner eyelid, brow and forelock at 2154, or the long
shoulder fold at 3252, at the full 2560 × 1080.

The [contour tests](../../tests/v2/test_contour.py) isolate a straight
stroke, translate two closed loops together and check for paper between
individual tufts. They catch an accidental solid pen, a filled centre
or a pattern tied to the screen. The pressure curve is a drawing rule.
It cannot recover the exact brush pressure in the study. Very fine
strokes have less room to separate after sampling and encoding.

## Shot notes

| Source frames | Drawing and performance |
| --- | --- |
| 185–205 | [Two currents](../../xcm/v2/shots/current.py) fold back through the rim. The broad tributaries leave broken edges inside the fine plumes. The drops still arrive separately. |
| 565–640 | [The battle](../../xcm/v2/shots/battle.py) gives the near and far ranks separate exposure and spacing. Inspect the pan before the two large heads cross. |
| 923–1123 | [Sha](../../xcm/v2/shots/sha.py) turns through a violet opening. A small ink core grows before the brows curl in front. Check the red eyes and the back of the mane in the wide view. |
| 1124–1277 | Gold specks move in the blue wash at the shoulders. Two banks of pale mist frame the tumble. A curved trace leads out of the turn before the vertical brush closes. |
| 1501–1690 | The child rises in the pond. Worn plaster and the bamboo blind catch the light. The near eye disappears behind the cheek at 1646 and reappears at 1658. Several short tips soften the collar shadow. |
| 1785–2024 | Follow the hands on the skewer and wicker, the bow at 1930 and the helper's hand around the elder's sleeve. The [figure](../../xcm/v2/characters/figure.py) keeps separate poses for taking and supporting weight. |
| 2304–2348 | The [outer locks](../../xcm/v2/characters/turn.py) turn with a second gust at 2307. Both eyes stay visible at 2339–2341. The first diagonal stroke passes behind the muzzle at 2346. |
| 2351–2462 | The low view into the mouth and the fixed paws carry through the roar. Watch the spring at 2405 and the [dive](../../xcm/v2/characters/pounce.py) in silhouette. The face returns at 2421. Two adult and child pairs share their respective grip points as the gust passes. |
| 2462–2580 | [The chase](../../xcm/v2/shots/pursuit.py) passes over a ridge into a street. Rooflines and dust move at different rates. The second gust carries through the retreat. |
| 2703–3065 | The camera moves in on the scrolls. A red braid unrolls into paper cylinders. The runner rises clear of the subtitles. The burst breaks into curved tips before the tilt from a single spark to the village. |
| 3066–3257 | The near rings pass above and below the face. The hands trail at different heights and the lining turns between the feet. The raised shoulder leads the [dive](../../xcm/v2/characters/flight.py). |
| 3258–3339 | The reverse keeps the hand in front. Mist crosses behind the heads. At 3313 light leaves the wrist, cutting through dark pools before [an irregular front](../../xcm/v2/shots/daybreak.py) spreads across the field. |

The tests for [the wind](../../tests/v2/test_wind.py),
[opening ink](../../tests/v2/test_ink_wakes.py),
[the chase](../../tests/v2/test_pursuit.py) and
[daybreak](../../tests/v2/test_daybreak.py) let you edit the poses and
check the important overlaps without the private study.

## What changed in the encoded picture

Both columns use 2560 × 1080 H.264 viewing copies and the same study.
The [review](../../xcm/v2/review.py) takes the equivalent of source rows
48–415 at 640 × 184. SSIM compares luma structure. Edge distance measures
the mean clipped displacement of contours in source pixels, with lower
values indicating closer alignment. The first four rows use the original
[windows](../../xcm/v2/progress.py). Detail ranges include both endpoints.
These scores include the scenery. They cannot measure the quality of a
brush stroke, a handoff or the lettering below the crop.

| Window | C+ SSIM | D SSIM | C+ edge px | D edge px |
| --- | ---: | ---: | ---: | ---: |
| Story · 3240 frames | 0.49958 | 0.50394 | 6.2919 | 6.1112 |
| Nian · 801 | 0.47796 | 0.49107 | 6.2538 | 6.1260 |
| Ensemble · 953 | 0.48096 | 0.48037 | 5.1516 | 5.0941 |
| Acting · 1754 | 0.47959 | 0.48526 | 5.6550 | 5.5653 |
| Opening · 185–205 | 0.13273 | 0.12416 | 4.5239 | 4.2940 |
| Clan leaders · 560–667 | 0.29354 | 0.31204 | 4.5794 | 4.6818 |
| Funnel · 923–940 | 0.14471 | 0.16416 | 5.1243 | 4.8606 |
| Sha · 963–971 | 0.23365 | 0.26912 | 7.1694 | 6.3551 |
| Wide view · 1077–1123 | 0.42123 | 0.42846 | 4.7910 | 4.6100 |
| Fall · 1124–1217 | 0.55414 | 0.51804 | 6.7820 | 6.6913 |
| Pond · 1478–1573 | 0.61460 | 0.61595 | 4.7719 | 4.7912 |
| Waking · 1618–1669 | 0.52188 | 0.52822 | 5.6680 | 5.6349 |
| Gifts and bow · 1718–1939 | 0.43729 | 0.42487 | 4.8942 | 4.6856 |
| Healing · 2106–2189 | 0.63070 | 0.63224 | 5.4096 | 5.3692 |
| Clasp · 2304–2314 | 0.31178 | 0.37575 | 3.8719 | 3.4844 |
| Both eyes · 2339–2341 | 0.20937 | 0.21368 | 4.3160 | 4.2765 |
| Ink crossing · 2346–2353 | 0.37988 | 0.39958 | 7.9125 | 7.2111 |
| Roar · 2366–2391 | 0.31346 | 0.31730 | 5.5927 | 5.5650 |
| Spring · 2392–2410 | 0.38133 | 0.38943 | 5.9088 | 5.7400 |
| Dive into the valley · 2417–2423 | 0.53044 | 0.66854 | 8.0310 | 6.5242 |
| Family · 2446–2461 | 0.37663 | 0.38958 | 6.2582 | 5.8507 |
| Street · 2472–2547 | 0.41672 | 0.48980 | 8.3596 | 7.9448 |
| Scrolls · 2697–2746 | 0.49317 | 0.45773 | 4.8222 | 4.9237 |
| Coils · 2747–2862 | 0.42959 | 0.37538 | 7.0828 | 6.1557 |
| Ascent · 3163–3184 | 0.54825 | 0.59168 | 6.2305 | 6.4235 |
| Flight · 3230–3257 | 0.45046 | 0.45446 | 7.1172 | 7.2215 |
| Reverse · 3258–3312 | 0.66867 | 0.65134 | 7.3448 | 7.3473 |
| Light · 3313–3339 | 0.74222 | 0.72683 | 7.7950 | 7.6382 |

### Where the drawings differ

The story clears 0.50 and both individual cast windows clear 0.48.
**Acting falls short of 0.50 by 0.01474.** Its contour distance is
within the 6 px target. The six forehead samples are within 2% on each
axis. The largest error is 1.04% vertically at 1129. The coarse timing
search matched 66 of 108 peaks within one frame, up from 63 in C+.
The search uses a small three-frame comparison. A different silhouette
can change the match even when a cut falls on the same exposure.

- At 195 the pale centre opens to a different shape. The two outside
  currents are still finer and more continuous than the study. At 928
  the violet bands follow a more regular spiral. At 1143 the open
  slits between strokes let more light through.
- At 1785 and 1853 the hands keep their grip, but the framing of the
  donors and the background wash differ. The gifts lose structural
  similarity and gain contour alignment. At 2307 the second bend in
  the hair recovers much of the loss at the clasp in C+.
- The change of view at 2345 has a cleaner, more widely separated mane.
  At 2351 the eye is visible through the moving gap. It also shows more
  teeth than the study. The valley and street gain on both measures,
  especially during the ink reversal at 2507–2508.
- The scrolls fill more of the field at 2703. Their spacing and the
  faces behind them differ. The largest single loss relative to C+ is
  at 2760. The drawing already shows separate paper rolls. By 2788
  the study fills the frame with streaks of red and gold while the
  D camera still shows the upper edges of the rolls. The explicit
  shapes keep the transition from the braid to the running figure clear.
- At 3251 the hand turns sooner across the body. The final mist and
  spreading light retain the cut at 3258 and the wrist contact at 3313.
  The cloud boundary is more rounded than the branching edge in the study.

## Checking the cut

The viewing copy and the FFV1 master each have 3342 frames at 30 fps.
The first 3240 tell the story. The 102-frame closing card is outside the
comparison. FFmpeg decoded the MP4 with both streams at playback speed
through 111.4 seconds with no dropped or duplicated output frames.
The review included four exposures around each of the 12
joins and each story unit's lowest-scoring frame. A local reel pairs
22 excerpts at normal speed with the matching bars of music. A second
reel slows 21 movements to inspect the eyes, grips, silhouette changes
and the hand leading the light.

The 48 kHz stereo score has 5,347,200 samples per channel. The WAV, ASS
and both SRT files match C+ byte for byte. The MP4 measured −14.22 LUFS
and −3.38 dBTP. Cross-correlation against the WAV found zero lag in each
of 112 successive blocks per channel, including the last 0.4 seconds.
This checks the alignment of the encode with the composed score. The
listening check used four contiguous excerpts from the decoded stereo mix.

All 36 bilingual cues were checked at their midpoints on the encoded
picture. The white lettering and its shadow remained distinct there.
The midpoint check does not cover every frame of a fade. Over ten lines
shared with V1, the mean absolute relative errors were 1.9% in aspect
and 4.9% in ink fraction. Those measurements describe the silhouettes.
They cannot detect a wrong character.

The [independent build](reproduction.md#independent-build-of-the-d-candidate)
reproduced the viewing copy byte for byte. After reviewing D, the
maintainer requested one last correction to Nian's cheeks, chin and hair.
See [the final cut](final.md) for the release.
