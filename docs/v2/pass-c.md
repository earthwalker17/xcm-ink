# Pass C · The opening current and Nian's turn

[Shot guide](production.md) · [B+](pass-b-plus.md) · [Rebuild](reproduction.md)

Watch the white part of the pool at 185. At this point there is already
a large dark spiral. A narrow sliver of paper opens between two arcs of
ink, the black drop separates and the white dot follows. You can change
the moment when the two banks meet without changing the camera.

Numbers below use display order in the supplied study. Subtract 100 and
divide by 30 for seconds in the new cut. Picture timing, music, captions
and the closing card retain the B+ edit. The drawings, exposure keys,
brush loads and seeds are authored in Python. The reference helped
locate poses, occlusions, changes in scale and cuts. Only the private
comparison uses decoded reference frames.

## Wind the stream into a pool

In [current.py](../../xcm/v2/shots/current.py), `current(n)` controls
radius, angle and how much of the incoming stream has joined the rim.
Try changing just the last value. With a loose spiral, the radius of a
stroke decreases from its trailing end towards its head. As the stream
tightens, the very same points approach a broken ring. The outer wisps
have a different path and keep moving while the centre clears.

The inner banks wrap around two centres, each half a radius from the
middle. The twist varies along the bank. Reducing it reveals the S.
At 172 the centre is still dark. At 185 only the dark drop has started
to separate. At 205 both are visible. The [tests](../../tests/v2/test_currents.py)
check that order, rotation and radius independently. The motion comes
from curves with a prescribed time course. There is no fluid solver.

## Turn a face without stretching the drawing

The [head](../../xcm/v2/characters/village_head.py) has four elliptical
sections from cheek to chin. Each section has a width and separate
front and back depths. For a section with half axes `a` and `b`, the
horizontal displacement after turning through angle θ is
`x cos θ + z sin θ`. The extreme on the ellipse is at the point
proportional to `(a² cos θ, b² sin θ)` relative to its centre. Project
that point, including its depth when nodding, and repeat on the other
side. These contacts define two ink curves that meet under the chin.

The nose projects past the cheek in profile. The far eye closes behind
the bridge and the ear crosses the pivot as Nian looks away. At 1650
the head has turned 107° left. Look for the near eye on the return at
1659 and both eyes by 1666. [Figure](../../xcm/v2/characters/figure.py)
delays the shoulder turn by three frames and the long locks by four.
The child, basket and bow use the same head with different pitch and
gaze. The [clasp](../../xcm/v2/characters/turn.py) keeps the palms
together as the face turns to the right. The silhouette and visible
features are redrawn in depth order. Ears, bangs and expressions still
use stylized strokes and explicit overlap rules.

## Follow the contacts

| Frames | What to inspect | Where to edit |
| --- | --- | --- |
| 341–418 | The near skeleton passes the rising chest. Follow the collarbone into the elbow, the two forearm bones and the curling fingers. Groups of skulls drift at three depths with different pitch, gaps and exposure above the bank. | [River](../../xcm/v2/shots/river.py) |
| 406–509 | Four layers of blades pass at different speeds. The small flowers clear the frame before the large cup folds inward. Veins turn with each petal. | [Blossom](../../xcm/v2/shots/origins.py) |
| 789–1015 | Two plumes rise from separate bases. Their centre lines, travelling ripples and density differ. Watch the upward pan, where the smoke continues beyond the ridge. | [Sha](../../xcm/v2/shots/sha.py) |
| 1016–1123 | Fog covers the pullback at 1022. Debris fills the lens for three frames. Follow the ape's fists, the serpent, the banking bird, the distant winged beast and the multiple necks behind the guardian. Nian enters with her back to the viewer. | [City](../../xcm/v2/characters/bestiary.py) and [jaws](../../xcm/v2/characters/chimera.py) |
| 1124–1216 and 2322–2358 | Horns, cheek curls, brow, nose and lower teeth move against one another. During the reversal the long locks clear the paper at 2336–2338. | [Beast head](../../xcm/v2/characters/lion.py) and [fall](../../xcm/v2/characters/pounce.py) |
| 2359–2580 | The chest rises before the hips. Both hind paws stay planted from 2372 through 2404. The front paw lifts, returns and takes weight before the jump. The crown reappears through smoke. | [Legs](../../xcm/v2/characters/prowl.py) and [foot tests](../../tests/v2/test_beast.py) |
| 2794–2979 | The smaller running silhouette passes behind the nearest coil. Sparks separate as the camera tilts up from the valley. | [Cub](../../xcm/v2/characters/cub.py) and [festival](../../xcm/v2/shots/festival.py) |
| 3230–3339 | The sleeve shortens and the hair trails the turn. The angle reverses at 3258. Four snouts approach on separate arcs over the wind and distant ridges. The light starts on Nian at 3313 and spreads across the jaws. | [Flight](../../xcm/v2/characters/flight.py) and [daybreak](../../xcm/v2/shots/daybreak.py) |


## Matched previews

Each row compares the B+ and C encodes against the same local cut. The
reference is 1280 × 540. Keep rows 48 to 415 inclusive, reduce to 640 × 184
and measure luma SSIM and symmetric edge distance. The distance is clipped
at 12 reference pixels. Higher SSIM and lower distance mean a closer match.
Both metrics include the scenery. Neither measures joint placement or the
quality of a turn. The caption band and the 102-frame title are outside
the measurement. [The windows](../../xcm/v2/progress.py) use the same
frames in both cuts. The selected passages below overlap.

| Window | Frames | B+ SSIM | C SSIM | B+ edge px | C edge px |
| --- | ---: | ---: | ---: | ---: | ---: |
| Story | 3240 | 0.50249 | 0.50769 | 6.5390 | 6.3457 |
| Nian | 801 | 0.48898 | 0.48884 | 6.4804 | 6.3268 |
| Ensemble | 953 | 0.48740 | 0.48648 | 5.2240 | 5.2040 |
| Acting | 1754 | 0.48812 | 0.48756 | 5.7978 | 5.7167 |

| Source frames | B+ SSIM | C SSIM | B+ edge px | C edge px |
| --- | ---: | ---: | ---: | ---: |
| 125–177 | 0.30648 | 0.31369 | 6.5064 | 5.4704 |
| 178–214 | 0.15054 | 0.15772 | 4.8779 | 4.5596 |
| 215–322 | 0.33074 | 0.35742 | 5.7054 | 5.1882 |
| 340–405 | 0.36779 | 0.42517 | 7.1071 | 7.5118 |
| 406–509 | 0.70147 | 0.71054 | 9.2660 | 8.0995 |
| 789–860 | 0.26265 | 0.23118 | 5.1264 | 4.5959 |
| 861–958 | 0.26407 | 0.34245 | 6.6310 | 6.8345 |
| 959–1015 | 0.46478 | 0.44265 | 6.4179 | 6.0655 |
| 1016–1123 | 0.46081 | 0.48407 | 8.4552 | 6.8051 |
| 1077–1123 | 0.36245 | 0.42756 | 7.2832 | 4.8287 |
| 1124–1216 | 0.55750 | 0.55481 | 7.1718 | 6.7466 |
| 1598–1718 | 0.48515 | 0.48200 | 5.6329 | 5.6212 |
| 1719–1821 | 0.38085 | 0.37767 | 4.9750 | 4.9096 |
| 1822–1888 | 0.43972 | 0.43385 | 5.0731 | 5.0251 |
| 1889–2009 | 0.56417 | 0.56598 | 5.5012 | 5.4373 |
| 2225–2226 | 0.20257 | 0.21127 | 6.7243 | 6.7190 |
| 2304–2321 | 0.39525 | 0.38851 | 3.9667 | 3.9113 |
| 2322–2358 | 0.33985 | 0.33515 | 6.5148 | 6.4036 |
| 2359–2410 | 0.33851 | 0.33390 | 5.9684 | 5.7052 |
| 2411–2471 | 0.49875 | 0.50739 | 8.2973 | 7.6644 |
| 2472–2547 | 0.43032 | 0.42463 | 8.4200 | 8.3744 |
| 2548–2580 | 0.27540 | 0.27762 | 5.4436 | 5.1341 |
| 2794–2862 | 0.39155 | 0.39803 | 6.8054 | 6.6944 |
| 2956–2979 | 0.25648 | 0.32918 | 6.8627 | 7.7447 |
| 3230–3257 | 0.45851 | 0.46180 | 7.5303 | 7.1357 |
| 3258–3312 | 0.66850 | 0.67701 | 9.2541 | 7.3800 |
| 3313–3339 | 0.75367 | 0.74712 | 8.0045 | 7.7964 |

## What changed after the first edit

- The outer ink hung off the sides of the frame after the centre had
  cleared. Returning the ends to the rim brought the 215–322 SSIM from
  0.25214 in the first C edit to 0.35742. The two drops now appear at
  different times. Around 193 the edges are still much smoother and the
  pigment is more uniform than in the study.
- The early Sha drawing had an even fan of spikes over the eyes. The
  last take uses eight curls and two flanking groups of brush marks.
  The eyes and teeth read more clearly. The dark mass at 963–971 still
  occupies too much of the pale background. The final take loses SSIM
  there. The violet funnel at 928 has the lowest score in the preview.
- Nian's long locks crossed open paper at 2336–2338. Narrowing the
  incoming locks and clearing the front view brought the change at
  2322–2358 from 0.31114 to 0.33515. The chase matches better overall.
  Inspect the foreshortened head at 2419 and the lifted paw at 2446.
- The projected head and handoffs lose a little SSIM. Edge distance
  improves across waking, the gifts and the bow. Check the sharp turns
  in motion. The 1754-frame acting window is still below 0.50.

## Full-size candidate

The 2560 × 1080 candidate was drawn again from all thirteen units. The
table compares the encoded viewing copies at that size. The frozen
`film-v2.0` is the last earlier full-size release. B+ was reviewed at
preview size. Sampling, antialiasing and encoding differ between the
preview and delivery pipelines, so use each table for its own comparison.

| Window | Frozen SSIM | C SSIM | Frozen edge px | C edge px |
| --- | ---: | ---: | ---: | ---: |
| Story | 0.46474 | 0.50034 | 6.8985 | 6.3123 |
| Nian | 0.44265 | 0.48107 | 6.9196 | 6.2973 |
| Ensemble | 0.41117 | 0.48095 | 6.1240 | 5.1836 |
| Acting | 0.42555 | 0.48100 | 6.4873 | 5.6922 |

The story just clears 0.50. The acting window misses by 0.019.
The six forehead checks are within 2% on each axis. The largest
deviation is 1.04% vertically at 1129. Of 108 high-change reference
events, 62 matched within one frame, up from 37. This check finds the
nearest three-frame match in a ±3 frame window at 80 × 23. A different
silhouette can also move the minimum. Look at the drawings around the
event before shifting an exposure.

The 3342-frame H.264 copy runs 111.4 s at 30 fps. The FFV1 master and
the WAV share 5,347,200 identical PCM24 samples per channel. The
48 kHz stereo viewing mix measured −14.22 LUFS and −3.38 dBTP. Six
five-second downmix comparisons with the score had zero sample lag.
These are spot checks. A continuous stereo listening pass and an
independent rebuild remain for D.

## Priorities for D

Keep the planted contacts and the reverse at 3258. Compare the brush
breaks at 185–205 and 923–971, the movement of the near locks at
1643–1666, the fast pose changes at 2366, 2405 and 2462 and the cloud
edge at 3318. In the encoded candidate the trailing locks at 2346
still cross in straight bands and the shoulder at 3252 sits low.
The iris and face are drawn in separate views. Check
those transitions and the rise at 3163–3184 alongside the remaining
[B+ contacts](pass-b-plus.md#review-again-in-c). Allow for the clean
rebuild, final listening and the maintainer's decision on publication.
