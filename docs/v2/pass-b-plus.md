# Pass B+ · Hands, crowds and the closing brush

[Pass B](pass-b.md) · [Shot list](production.md) · [Arm drawing](animation.md) · [Rebuild](reproduction.md)

At 1499 the child and farmer are still. At 1500 and 1501 they turn.
At 1502 they hold again. The previous running cycle made both figures
bob even when the camera was the only thing moving. Matching the held
drawings helped more than adding in-between steps.

Frame numbers refer to the study. Subtract 100 and divide by 30 for
seconds in the review movie. U13 has its own 102-frame duration.
The supplied V1 film guided the lettering there. The edit, music,
translations and all 36 bilingual cues retain the B timing.

## What to watch

| Source frames | Action | Drawing choices |
| --- | --- | --- |
| 502–557 | The leaves clear and the two sides close in | [Two separately seeded washes](../../xcm/v2/shots/battle.py) carry the deep ranks. A second layer moves the riders and pennants against them. The radial blur narrows as the camera settles. |
| 558–788 | Four faces, the turn, the fall and the plea | [Four performers](../../xcm/v2/characters/clans.py) have distinct hairlines, brows, profiles and expressions. Close and reverse views have different hand contours. Follow the open fingers past the face at 661 and count the supporting and raised hands at 715. |
| 1478–1573 | The pond comes into focus | [The figures](../../xcm/v2/characters/pond.py) settle into two poses. Compare the feet against the water. [The eyelid](../../xcm/v2/shots/lotus.py) conceals the cut to the farmer at 1529. His open palm appears at 1531. |
| 1719–2009 | The child offers a sweet and a man brings fruit | The [sweet](../../xcm/v2/characters/sweets.py) and the fingers are separate drawings. The child lets go at the exchange. At 1834–1839 [Nian](../../xcm/v2/characters/figure.py) turns her wrist before the palm opens. The hands under the basket follow its rim from 1853. |
| 2184–2321 | Nian closes her fist, lifts both palms and turns | [The finger contours](../../xcm/v2/characters/gesture.py) shorten at different rates. Compare 2196 and 2250. Each raised sleeve reaches from elbow to curved cuff. At 2291 the cheek pose replaces the spread fingers. The hands meet at 2304 and share one edge through the [turn](../../xcm/v2/characters/turn.py). |
| 2564–2580 | A man braces against two gusts | Watch the [left foreground](../../xcm/v2/characters/retreat.py). The hand opens sideways at 2566, rises at 2568–2570 and 2576–2578 and drops back after each lift. |
| 2581–2746 | The rumour travels and the crowd unrolls the paper | Compare the palms at the mouth, moustache and chin in [the conversation](../../xcm/v2/characters/rumour.py). The [paper](../../xcm/v2/characters/reunion.py) stays partly rolled until 2701. Read 五路财神相照应 from the upper right down to the left. The crossing scroll still obscures parts of 方 and 福. |
| 3228–3339 | Dive and reverse angle | [Overlapping fingertips](../../xcm/v2/characters/flight.py) shorten into profile near the belt. A thumb overlaps the trailing hand. A small pale hand remains visible beyond the dark sleeve on the reverse. |

## Two scales of writing

The [closing brush](../../xcm/v2/lettering/titling.py) draws 年年有熊 as
four individual impressions. The first 年 carries a long, dry vertical.
The second sits lower and uses a smaller load. The diagonal in 有 leads
into a dark shoulder on 熊. Follow the lower dots as they join the tail.
The raised edges break into separate hairs, with some clear paper between
them. The paw stamp reverses the contrast. 熊 occupies the left half,
with 出 above 没 on the right. The cuts widen at this scale to survive
downsampling.

The stroke shapes and spacing were drawn by eye. Fixed seeds control the
bristles and wash. The [card](../../xcm/v2/lettering/card.py) times the
impressions, the delayed dry ends and the bloom. It keeps the English
title, study credit and attribution. Rebuilding requires no movie, image
of a glyph, external typeface or recording.

## Measured on the encoded previews

The same reference, 640 × 184 luma crop and 3240 story frames as
[B](pass-b.md#matched-previews) were used. Higher SSIM and lower clipped
edge distance indicate a closer match over the whole crop. Small hands
occupy very little of it. Neither value judges anatomy, and neither
includes the new card. Compare the poses and the motion as well.

| Window | Frames | B SSIM | B+ SSIM | B edge px | B+ edge px |
| --- | ---: | ---: | ---: | ---: | ---: |
| Story | 3240 | 0.49939 | 0.50249 | 6.6091 | 6.5390 |
| Nian | 801 | 0.48858 | 0.48898 | 6.4843 | 6.4804 |
| Ensemble | 953 | 0.47725 | 0.48740 | 5.4487 | 5.2240 |
| Acting | 1754 | 0.48242 | 0.48812 | 5.9216 | 5.7978 |

| Source frames | B SSIM | B+ SSIM | B edge px | B+ edge px |
| --- | ---: | ---: | ---: | ---: |
| 510–557 | 0.49943 | 0.54393 | 6.0399 | 4.7207 |
| 558–583 | 0.34614 | 0.32633 | 4.9597 | 4.4323 |
| 584–631 | 0.18888 | 0.18943 | 4.2804 | 4.0609 |
| 632–669 | 0.42267 | 0.43340 | 5.8008 | 5.4441 |
| 670–788 | 0.58939 | 0.59068 | 5.5726 | 5.5497 |
| 1478–1530 | 0.57604 | 0.65624 | 6.4342 | 5.1317 |
| 1531–1573 | 0.48747 | 0.56793 | 5.1179 | 4.2380 |
| 1822–1888 | 0.43994 | 0.43972 | 5.0674 | 5.0731 |
| 2270–2290 | 0.52980 | 0.53907 | 5.3366 | 5.1844 |
| 2304–2321 | 0.39531 | 0.39525 | 3.9664 | 3.9667 |
| 2548–2580 | 0.27237 | 0.27540 | 5.4296 | 5.4436 |
| 2697–2746 | 0.50646 | 0.50019 | 4.8235 | 4.8172 |
| 3228–3258 | 0.46525 | 0.46444 | 7.6253 | 7.6065 |

## Review again in C

1. **565, 607, 622 and 640.** The riders are sharper and more evenly
   spaced than the reference. The biggest SSIM drop is at 565. The
   foreground sweep, framing and clustered arms at 607 still differ
   markedly. Revisit the speed of the pan, motion blur and ground wash.
2. **1501 and 2010–2060.** The child's intermediate rise is a little
   large. The helper's far hand is small and still reads as parallel
   marks. Keep the elbow contact when changing the silhouette.
3. **2436 and 2448–2455.** The father's free arm lifts early. Check the
   contact between mother and child against the near cheek. Tiny hands
   can disappear into the face during the side chase.
4. **2704 and 3163–3184.** The whole group fits inside the wide frame
   longer than in the reference. Check the zoom on the scrolls. During
   the ascent the arms hang too symmetrically behind the light trails.
   Keep the newly visible hand when reviewing the change of view around
   3256–3259. The reference has already cut away by 3258.

Full-size checks cover 32 stills. The complete scored edit is a 1280 × 540
review. The delivery-size candidate and final listening remain ahead.
