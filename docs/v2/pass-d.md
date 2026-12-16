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
