# Pass A+ · Nian across the cut

[Animation controls](animation.md) · [Earlier portrait and pen](pass-a.md) · [Scope and fixed windows](../plans/v2-refinement.md)

The passes use the source clock. Subtract 100 frames and divide by 30 for
seconds in the preview. A and A+ are local reviews of the same cut. The
tagged master, soundtrack, bilingual cues and title retain their timing.
The later [Nian retake](#nian-retake) revisits U07 and the daybreak
close-up in U12. The A+ measurements below remain the comparison baseline.

## Measuring a standing pose

The supplied study shows the waist and hands clearly at 1746. On the
1280 × 540 field, the cheeks span roughly 68 pixels, excluding ears and hair.
The shoulder tips span about 150 pixels, or 2.2 face widths. The eyes lie
near row 199, the belt at 374–380, the wrists around 470–480 and the lowered
fingers near 530. The feet are out of view. These measurements support a
torso and arm length estimate. A full height in heads would be speculative.

At the previous head scale the belt was about 144 pixels below the eyes
and the wrists about 175. [The new figure](../../xcm/v2/characters/figure.py)
places them at 174 and 273, with 150 between the shoulder tips. At 1644
the eye lies near (766, 290), the chin near row 344, and the wrapping
crosses the shoulders around 343–370. The neck, bandage and shoulder line
turn with the weight of the body. Separate curves drive the hip shift,
recoil, bow and lag of the skirt. All points are authored in code.
The renderer reads neither the measurements nor the study.

### From the child to the basket

The child offers the sweet as Nian draws back. At 1785 the child's empty
hand and Nian's receiving hand share a projected contact. On the next
exchange the basket passes to Nian at 1853. Its two grip points are
(−53, 40) and (53, 40) in basket coordinates. They rotate with the rim
through the bow at 1910. [The tests](../../tests/v2/test_staging.py) check
contact, recoil and every occupied basket pose through 2009. The other
actors still need individual hand shapes, gazes and weight shifts in B.

### From the eye to the roar

The village reflected in the eye loses focus while the surface strokes
remain sharp. The ink strikes on 2225 and 2226 have separate shapes.
The flare clears to a cool centre between warm edges. Open palms hold
through 2290, turn toward the cheeks on 2291 and meet beneath the chin
on 2304. Changing the hand also changes the cuff, forearm and the
crescent of light between each palm and the hair.

At 2311 the reference places the closed eyes near row 300, the paint near
(690, 236), the chin near (660, 400) and the fingertips just below it.
The [turn](../../xcm/v2/characters/turn.py) holds four drawings across the
U08/U09 cut. The authored yaw values 0, 0.43, 0.70 and 1 describe a
sequence of views, without implying a calibrated angle in degrees.
The far lash and its red crease compress together, the near ear crosses
the jaw and the tip of the nose reaches the outline in profile. Delaying
the spread of the longer locks on the first turn keeps both temples
readable. Individual strands still move within a hold.

## Coverage and comparison

Compare the A program at `f2ac394` and A+ at `3d6f738` with the private
reference at matching exposures. Each uses the same 1280 × 540 preview
quality and H.264 settings. The [review](reproduction.md#optional-private-comparison)
uses source rows 48–415, reduced to 640 × 184. Each frame has equal
weight. Luma SSIM uses valid 11 × 11 windows. Edge distance is the mean
symmetric clipped distance in source pixels, so lower is better. Both
include scenery, lighting and the rest of the cast. The fixed Nian group
includes the reflection and chase. The gifts belong to the ensemble group.

| Group | Frames | SSIM A | SSIM A+ | Edge A | Edge A+ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Story | 3240 | 0.47606 | 0.48286 | 6.8857 | 6.8195 |
| Nian | 801 | 0.46600 | 0.48317 | 6.7095 | 6.6445 |
| Ensemble | 953 | 0.41794 | 0.42556 | 6.1791 | 6.0273 |
| Acting | 1754 | 0.43989 | 0.45187 | 6.4213 | 6.3092 |

The unit means below include all 3240 story frames. An unchanged entry
means the same A reel was used. The 102-frame end title is outside the
comparison.

| Unit | A | A+ | Drawing and staging |
| --- | ---: | ---: | --- |
| U01 | 0.34628 | 0.34628 | Unchanged opening scroll |
| U02 | 0.57165 | 0.57165 | Unchanged destruction and regrowth |
| U03 | 0.42309 | 0.42309 | Unchanged fighters and kneel |
| U04 | 0.36171 | 0.36137 | Nian enters at the lower edge under Sha |
| U05 | 0.64379 | 0.66267 | Fall, impact, plume and ink reversal |
| U06 | 0.64071 | 0.64071 | Unchanged farmer and pond |
| U07 | 0.40709 | 0.42308 | Waking, recoil, two exchanges and bow |
| U08 | 0.50449 | 0.51286 | Reflection, recovery, clasp and first turn |
| U09 | 0.35714 | 0.39327 | Profile, roar, change of direction, landing and chase |
| U10 | 0.38984 | 0.39392 | Both disguises in the whisper |
| U11 | 0.55330 | 0.55325 | Retreat, scale and mane |
| U12 | 0.58742 | 0.58659 | Ascent, radiant portrait, dive and reverse |

The following details overlap the fixed groups. Ranges include both ends.
D is the named preview study. The other selections isolate acting beats.

| Source frames | Beat | SSIM A | SSIM A+ | Edge A | Edge A+ |
| --- | --- | ---: | ---: | ---: | ---: |
| 1124–1147 | Fall | 0.30454 | 0.37106 | 6.5159 | 6.2730 |
| 1598–1718 | Waking | 0.46558 | 0.48242 | 5.7787 | 5.7016 |
| 1719–1821 | Sweet | 0.30605 | 0.33295 | 4.9854 | 4.6226 |
| 1822–1888 | Basket | 0.34161 | 0.35188 | 6.0701 | 5.8790 |
| 1889–2009 | Bow and gifts | 0.47087 | 0.47990 | 6.4835 | 6.0774 |
| 2090–2261 | Pullback through recoil | 0.59428 | 0.60631 | 5.7005 | 5.8301 |
| 2109–2234 | D | 0.63851 | 0.65048 | 5.5914 | 5.7475 |
| 2130–2222 | Healing close-up | 0.67413 | 0.68874 | 5.7312 | 5.9475 |
| 2262–2290 | Opening palms | 0.52636 | 0.53317 | 5.5308 | 5.5258 |
| 2291–2303 | Hands near cheeks | 0.51781 | 0.55750 | 4.2316 | 3.9025 |
| 2304–2310 | Clasp | 0.39863 | 0.38466 | 4.7906 | 4.0764 |
| 2311–2314 | First turn | 0.38614 | 0.40177 | 5.2761 | 3.9688 |
| 2315–2318 | Second turn | 0.39276 | 0.39562 | 5.2781 | 3.7848 |
| 2319–2321 | Profile | 0.35204 | 0.41101 | 6.3571 | 3.9485 |
| 2311–2321 | All three turned views | 0.37925 | 0.40205 | 5.5716 | 3.8963 |
| 2349–2354 | Change of direction | 0.18368 | 0.44070 | 10.2514 | 8.9780 |
| 2596–2652 | Whisper | 0.30765 | 0.31486 | 7.6508 | 7.1140 |
| 2794–2862 | Retreat | 0.39178 | 0.39151 | 6.7984 | 6.8021 |
| 3228–3258 | Dive | 0.46020 | 0.46629 | 8.8972 | 7.6686 |
| 3259–3311 | Reverse | 0.67834 | 0.67439 | 9.4591 | 9.2653 |

The healing close-up reaches 0.68874. The 0.60–0.80 aspiration
remains out of reach for the story average on these previews. Scores
describe image structure and have no direct interpretation as a percentage
of likeness. In particular the improved eyelids and chin still sit in a
heavier, more regular mass of hair than in the reference. More visible
brush texture can also move the two measurements in different directions.

## What to check next

- At 620–625 the fighters fill different parts of the frame and the rear
  row merges with the foreground. At 2966–2969 the bright core of the
  firework is missing and the outer trails extend too far. These are among
  the weakest matches in the complete decode. Review the first in B and
  the second during integration.
- The frontal clasp lost 0.014 SSIM while edge distance fell by 0.71 px.
  The initial emergence, retreat and some of the ascent remain slightly
  weaker in SSIM. The chase has a higher mean edge distance. The dive
  improves in both measures, while the reverse after 3259 loses some SSIM.
  Keep checking the silhouette against the effects at playback speed.
- The forehead paint fell within 2% of both frame dimensions on all six
  checks at 1129, 2116, 2154, 2254, 2300 and 3214. The check locates a red
  component in a 960 × 405 comparison image. The largest vertical error
  was about 0.96% at 2254. It cannot detect cheek or wrist errors.
- The complete 30 fps preview and the matched excerpts were decoded on
  the playback clock. Three five-second samples of each mono downmix
  aligned with the intended 48 kHz score at zero sample lag. The turn
  proof repeats each exposure six times in silence. Sixteen stills were
  rendered at 2560 × 1080. Final delivery still needs its own encode,
  listening pass, comparison and independent rebuild.

## Nian retake

The earlier turn changed drawings at 1639 and 1664. Closing the eyelids
also painted a dark lock across the temple. The [new drawing](animation.md#carrying-the-same-face-through-a-wide-shot)
uses one projection from front to profile. At 1636–1638 inspect the space
between the far eye and bridge, and follow the outline past the mouth.
The chin used to pull the control point of the far jaw outside the cheek.
Limiting that point to the inside of the cheek removes the notch at the lip.

For a local timing check, measure the mean absolute change in expanded
luma between successive frames in a fixed rectangle. On the 1280 × 540
previews, use columns 681–999 and rows 168–408 over 1625–1666 inclusive.
The peak fell from 32.64 to 27.57 on a 0–255 scale. The mean absolute
change between successive readings fell from 3.09 to 1.72. At 1639 and
1664 the readings themselves increased. Motion through the window was
more even. A moving camera or a different hair silhouette can change
these values, so inspect the sequence and both reversals as well.

At 1844 the bridge is now 2.46 drawing units to the right of the shoulder
centre and 11.47 from the pelvis. Previously those distances were 15 and
42. The elbows follow the lift and the hands approach the tilted rim before
1853. The cut to the bearer waving remains. The donor still needs a view
from behind during the offer. At 3220 the head holds at 7 degrees of roll,
then reaches 11 at 3229. The shoulder carries the turn into the dive.

These comparisons use the same scene crop and clocks as A+ with both
encoded previews decoded in display order. Edge distance is in pixels.

| Source frames | Action | A+ SSIM | Retake SSIM | A+ edge | Retake edge |
| --- | --- | ---: | ---: | ---: | ---: |
| 1598–1718 | Waking | 0.48242 | 0.48515 | 5.7016 | 5.6331 |
| 1719–1821 | Sweet | 0.33295 | 0.33546 | 4.6226 | 4.6673 |
| 1822–1888 | Basket | 0.35188 | 0.36012 | 5.8790 | 5.8119 |
| 1889–2009 | Bow and gifts | 0.47990 | 0.48098 | 6.0774 | 6.0895 |
| 3185–3229 | Daybreak close-up | 0.62100 | 0.62589 | 8.4309 | 7.8980 |
| 100–3339 | Story | 0.48286 | 0.48332 | 6.8195 | 6.8100 |

The largest individual SSIM loss is 0.03558 at 3225 as the shoulder
advances. The sweet and later gifts also have slightly larger edge errors.
The cropped scene includes the villagers and background. Neither metric
isolates the face.
