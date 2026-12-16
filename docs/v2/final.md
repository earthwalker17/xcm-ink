# The final cut · film-v2.1

[Build](reproduction.md) · [Animation](animation.md) · [Previous cut](pass-d.md) · [Project](../../README.md)

Watch the line under Nian's eye at 50.80 seconds, when she wakes.
Follow it down to the chin at 56.17 and 58.43 as she takes the sweet and
then the basket. At 73.57 her fingertips meet under that same curve.
At 74.63 only the back of her head is visible. Ten frames later, a
different face emerges from the ink.

The times refer to the viewing copy. Frame numbers below refer to the
study. Subtract 100 and divide by 30 to convert between them.

## Where to lift the pen

In [D](pass-d.md), a notch for the lips was already visible when the
face looked straight ahead. The edge of the cheek, the shadow under it
and the stroke on the chin met in a dark corner. In the wide shot this
read as a broad lower face. In the close-up the corner held the eye as
the head turned.

The [village head](../../xcm/v2/characters/village_head.py) now narrows
below the sockets. A pair of cubics share a tangent at the near jaw.
The farther cheek rounds out beside the mouth before giving way to
the nose and lips in profile. The eyes still turn around their original
centres. The contour fades where the skin meets the throat. A short
stroke brings back the bottom of the chin. The [larger portrait](../../xcm/v2/characters/portrait.py)
uses the same short accent as the hands rise into the shot.

### Inspecting the silhouette

These are widths of the drawn mask in local head coordinates. For each
row, count the integer x positions from −128 to 128 inside the outline
returned by `_head` at zero yaw and pitch. The [head tests](../../tests/v2/test_head_turn.py)
also check the turn at 22 and 40 degrees.

| Height below the eye line | D | Final |
| ---: | ---: | ---: |
| 0 | 196 | 192 |
| 39 | 177 | 161 |
| 72 | 144 | 120 |
| 94 | 103 | 76 |
| 112 | 27 | 24 |

To check the ink alone, draw that same head with white skin over white
paper at 2× scale, weight 1, centred at (256, 256). In the rectangle
136 ≤ x < 376, 440 ≤ y < 494, the number of green-channel values below
110 falls from 596 to 221. This counts dark samples in an isolated
stroke test. It says nothing about the proportion of dark pixels in a
finished frame or the exact pressure of the original brush.

## The turn in ten frames

At 2311, 2315 and 2319 the [turn](../../xcm/v2/characters/turn.py)
leads with the head. A loose strand crosses the temple. The lower locks
gather in shadow behind the ear. From here the motion depends on changing
the silhouette of the whole mass.

| Frames | Held drawing | Look for |
| --- | --- | --- |
| 2322–2325 | Nape | A dark crown, short lifts around the part and a long return to the left. |
| 2326–2327 | Pivot | A raised part with smaller hooks and the weight of the lower hair swinging right. |
| 2328–2331 | Release | The crown clears the lower field and the tips run out of the upper right. |

The [three drawings](../../xcm/v2/characters/reverse.py) have separate
guides. Broad washes diffuse on a transparent layer. Each dry stroke
presses once and lifts as the tufts run out at different distances.
The seed belongs to the stroke, so the fibres stay still on a hold.
The [hair tests](../../tests/v2/test_hair.py) revisit the last frame of
each pose out of order to check both the holds and the sweep.

The locally supplied study guided the timing, relative widths, direction
and weight of the curls. The public renderer uses only authored geometry,
colour and seeds. The reference, comparison images and encoded movie stay
outside the repository.
