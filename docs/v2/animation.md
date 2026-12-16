# How a shot is drawn

[Timeline](production.md) · [Canvas](../../xcm/engine/canvas.py) · [Paper](../../xcm/engine/paper.py)

## From a centre line to a brush mark

At 1644, follow the stroke over the near shoulder. The collar darkens at
the turn and thins towards the cheek. To inspect this alone, draw one
open curve and one closed outline before paper and lettering.

```python
import cv2
from xcm.engine.canvas import Surface
from xcm.v2.characters.strokes import K, mark, shape

board = Surface(900, 340)
c = board.getCanvas()
c.clear(0xFFFFFCF6)
mark(c, "40 110 C260 -47 504 212 850 56", K, 25)
shape(c, "56 240 Q300 91 830 208 Q244 370 56 240Z", 0xDBD6CE, 17)
cv2.imwrite("strokes.png", board.pixels())
```

The [nib](../../xcm/engine/contour.py) follows each subpath in its own
coordinates. The incoming and outgoing directions give a local normal.
Their angle to the flat of the brush and the distance travelled determine
the radius. The hand presses twice, with shorter variations riding on
that motion. On an open path the heel starts small and the tip lifts.
On a loop the periodic pressure meets itself. The two sides of the loop
wind in opposite directions so that its centre remains open.

Three deposits share this guide. A pale fringe spreads furthest. A few
thin filaments separate from the body. A darker ribbon crosses a gradient
of wet and dry pigment anchored to the drawing. Translate a shoulder and
the pressure and dry gaps travel with it. The grain of the paper stays
still. Fine hatching and distant hairlines retain a single stroke.

Some [drawings](../../xcm/v2/characters/strokes.py) already specify the
two sides of a brush mark. For a dark brow or curl, vary the pigment
inside the silhouette and drag a narrow brush along its edge. For a
tapered cubic, separate the tufts at the belly and bring them together
at the tip. These choices leave the lettering, stamp and coloured light
with their own drawing tools. See the [D review](pass-d.md).

## An expression in three coordinates

In [Nian's drawing](../../xcm/v2/characters/nian.py), the origin is the bridge
of the nose. A pose has an eye position and a scale in the wide field. The
hair at the back is drawn first, followed by the robe, head, face and hands.
The head rotates about the eye line while the hem and the longer locks trail
the pose. This makes it possible to turn a glance without rotating the torso.

Try this from the repository root to inspect a pose without encoding a video.

```python
import cv2
from xcm.v2.render import Stage

stage = Stage(final=False)
rgb = stage.frame(2115, subtitles=False)
cv2.imwrite("pose.png", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
```

At this point in [the healing shot](../../xcm/v2/shots/power.py), the camera
has just moved through a pupil. The scene trades a small group of figures
for a large face. Look direction, eyelid closure, the red paint above the eyes,
the hand gesture and the colored light are distinct controls. The beast has a
separate muzzle, mane, eyes and articulated legs. A change in silhouette can
be drawn with a new pose during the transition.

### Directing the close-up

The pupil anchors the camera in `_camera`. For example, at 2116 the reflection
is centred at field x 590. The nose bridge is 47 model units to its right, so
at scale 1.67 the head goes at x 668.49. Both the clip circle and the eye use
the same radius. The early camera keys hold on twos and threes. As the face
comes into view the spacing narrows to single frames, settling at 2121.

The [portrait](../../xcm/v2/characters/portrait.py) turns by shifting the
bridge, jaw and hair part by different amounts. The far eye narrows and
disappears in profile. The near ear comes in front of the cheek. The iris
stays round behind a lid-shaped clip. During the cure, `nod` lowers the whole
head while `pitch` shortens the chin and shifts the forehead paint.

In [the arm drawing](../../xcm/v2/characters/gesture.py), a `Reach` locates
the elbow and wrist relative to the torso. The shoulder fold follows the
shrug. The right hand and cuff share a rotating wrist. Raising `grip` folds
the thumb behind the palm, shortens the fingers at staggered times and
widens their visible knuckles. In `_healing_pose` the eyes reopen at 2184.
The grip closes over 2211–2219, and two ink accents strike at 2225–2226.
Compare 2208, 2219 and 2254 with subtitles off to see the changing silhouette.
See the [A review](pass-a.md) for timing and framing observations.

### Carrying the same face through a wide shot

Step through 1634–1644 and back out of profile at 1656–1666. The
[village portrait](../../xcm/v2/characters/village_head.py) assigns a depth
to each landmark. The cheek at height 39 has a half-width of 81. It
extends from −42 to 96 along the depth axis. Yaw moves the silhouette
to a new tangent on this ellipse. The nose starts on the silhouette and
projects past it in profile. The chin turns at a radius of 58. Pitch
uses depth to lower the nose relative to the cheeks. The
two eyes have separate tangents, each turned outward by 28 degrees. A lid
narrows as its tangent turns away. The iris moves inside the clipped opening.
The cheek and jaw are ink curves that wrap around the projected landmarks.
At a blink, only the eyes change. The hair part follows the forehead and
the ends of the hair follow the turn four frames later.

In [the standing figure](../../xcm/v2/characters/figure.py), measure from the
bridge to the waist and wrist before scaling the whole actor. At 1746 the
head is drawn at 0.39 scale. The belt sits about 174 field units below the
bridge. Moving the hips sideways while
the shoulders tip gives a curve to the waist. At 1776 the near hand is
already moving away from the proffered sweet.

For a handoff, choose which object leads. At 1785 the child and Nian share
one contact in field coordinates. At 1853 the tilted basket becomes the
leader. Rotate two points under the rim by the basket angle, then add its
translation. Those points locate the wrists even when Nian bows. The elbows
can still move. The [staging tests](../../tests/v2/test_staging.py) invert
that transform for each exposure to check for drift. At 1844, watch the
bridge stay above the collar while the eyes lead the turn. The palm rises
towards the donor and then folds in towards the basket. The cap on the
forearm stays round even when the wrist nearly overlaps the elbow.

Step from 2310 to 2311, 2315 and 2319. [The turn](../../xcm/v2/characters/turn.py)
holds the head while the ends of the hair keep moving. In the portrait the
near ear covers the jaw, the far eyelid shortens and the tip of the nose
eventually breaks the outline. The hands follow a shorter arc. The turn
crosses a unit boundary, so both units call the same drawing function.
At 2322 [the reverse](../../xcm/v2/characters/reverse.py) takes over.
Follow the part as the head turns away, the forelocks rise and the ink
leaves the bottom of the picture. The [final review](final.md) describes
the holds and how to check the contour without the study.

For larger changes of view, [the beast](../../xcm/v2/characters/prowl.py)
and [the dive](../../xcm/v2/characters/flight.py) have separate drawings.
Watch the muzzle against the forelegs on landing and the hands against
the trailing cloth in flight. At 3220 the head holds at seven degrees of
roll. The shoulder comes forward first, then the head follows into the
cut at 3230. The [A+ review](pass-a-plus.md) records the
measurements, motion checks and remaining discrepancies.

## Sharing a shot

Two common problems are drawing a prop twice and detaching a character
when the camera moves. For the first, follow the red skewer through
1784–1786 in [the courtyard](../../xcm/v2/characters/sweets.py). Before
the exchange the child draws the sweet. From 1785 the
[standing figure](../../xcm/v2/characters/figure.py) owns it. The child
can keep a hand beside the grip for a moment. The
[contact tests](../../tests/v2/test_donors.py) record the canvas transform
where the sweet is drawn. There must be one drawing on each exposure.

For the second, change the sample above to 2024, 2065 and 2066. In
`_whorl`, the houses, [villagers](../../xcm/v2/characters/hamlet.py)
and [helper and elder](../../xcm/v2/characters/care.py) travel left by
2.9 field units per frame. Once focus begins to shift, the same group
is drawn to a separate surface and softened. The light and iris stay
on the original surface. At delivery the soft layer is twice as wide
as the field, so both its transformation and the blur radius double.

[Pass B](pass-b.md) follows the other groups from the opening confrontation
to the inscriptions on the red scrolls. The [B+ review](pass-b-plus.md)
follows a second pass on the hands and the closing calligraphy.

To check a hold, watch the limbs relative to the body. The camera in
[the pond shot](../../xcm/v2/shots/lotus.py) keeps moving while
[the child and farmer](../../xcm/v2/characters/pond.py) hold their
first pose. Only 1500 and 1501 use intermediate drawings. At 1502 the
figures settle into the second pose. On the next close-up, watch how
the spread fingers overlap the hat while the cuff stays behind the palm.

## Building up the picture

- [Brush primitives](../../xcm/engine/brush.py) taper between knots. Random
  bristles vary pressure and let a few threads of light cut back into dark ink.
  A slash in the village path notation starts a segment. Two, four and six
  values describe a line, quadratic or cubic curve.
- [The opening scroll](../../xcm/v2/shots/reed.py) builds ribbons from normals
  to a centreline. It samples smaller, repeatable pigment fields to give clouds
  a broken edge. The same seed tags the same material as the exposure changes.
- [The village](../../xcm/v2/shots/village.py) builds four backgrounds from
  branches, pencil marks, washes and architecture. A small cache holds two
  scenes. An approaching layer of window bars crosses in front of the seated
  figure as the camera pulls back. The same faces reappear around the lanterns.
- [The festival](../../xcm/v2/shots/festival.py) moves rolled red cylinders
  along two spirals and draws a nearer layer as the camera drops. Firework
  trails radiate with a diminishing radial velocity and a quadratic fall.
- The final painter resolves the 5120 × 2160 ink surface to 2560 × 1080.
  A seeded displacement field and an overlapping blur simulate paper fibres
  and a wet fringe. The drawing stays sharp under a small amount of diffusion.
  The preview uses the 1280 × 540 field directly.

## Editing motion

Use `key(frame, (at, value), ...)` to ease between irregular pose times.
A fixed pose can be held to an exact exposure. Choose independent pivots for
eyes, elbows, body and camera. Evaluate secondary motion against the source
clock so that seeking to a frame gives the same drawing as sequential playback.

When adding a brush, check its silhouette in motion at full size. A noisy
edge generated afresh on every exposure will shimmer. Attach the seed to the
drawing or let the paper stay fixed while the object moves across it.
