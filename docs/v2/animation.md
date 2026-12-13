# How a shot is drawn

[Timeline](production.md) · [Canvas](../../xcm/engine/canvas.py) · [Paper](../../xcm/engine/paper.py)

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
