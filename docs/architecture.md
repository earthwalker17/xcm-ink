# Production architecture

[Public build](../README.md) · [V2 production](v2/production.md) · [V1 archive](archive/v1.md)

The film number identifies an edit. The package number identifies a software
release. The accepted V1 lives at `film-v1.0`, with package version 0.1.0.
The widescreen production uses 0.2.0. Both CLI families share a Python
environment. The default study commands continue to address V1.

| Component | V1 | V2 |
| --- | --- | --- |
| Time | 876 display frames | Source-frame cues shifted onto 3342 output frames |
| Artwork | Private fitted contours | Public scene functions, paths and sparse keys |
| Rendering | OpenCV planes and paper diffusion | Headless Qt CPU surfaces, NumPy and OpenCV |
| Type | Fitted brush lettering, local Latin fonts | Procedural pen drawing in both languages |
| Music | Private event list | Public Python score and synthesis |
| Work | `.local/`, `private/` | `.local/v2/` |
| Release | `output/` | `output/v2/` |

## From a command to a picture

1. [CLI dispatch](../xcm/v2/cli.py) separates rendering and release commands
   from the optional, local-only study tools.
2. [Timeline](../xcm/v2/timeline.py) maps each display frame into a half-open
   interval. Shots are independently seekable. The source clock is an integer
   used for directing, so a film file is unnecessary.
3. [Stage](../xcm/v2/render.py) clears a reusable image, establishes drawing
   coordinates, calls a scene, restores the camera, applies lettering and
   finishes the paper surface. The engine draws through a small
   [canvas interface](../xcm/engine/canvas.py) backed by QPainter and QImage.
   Early prototypes used Skia. Qt improved CPU performance for large translucent
   gradients on the production machine. V1 and the landscape keep their original paths.
4. The encoder reads one RGB exposure at a time over a pipe. A successful reel
   is renamed into place, then gets a record containing the input signature,
   frame interval and file digest.
5. [Music](../xcm/v2/music/) runs independently from the same picture clock.
   [Delivery](../xcm/v2/deliver.py) verifies the reels, concatenates them and
   muxes PCM. It converts the lossless master to the release color space and
   validates the encoded outputs.

The shared V1 utilities used by V2 handle file digests, disk checks, PCM packing,
color conversion and comparison math. The older V1 shot constants never determine
the V2 edit. The private [reference review](../xcm/v2/review.py) can read a
local MP4 but its outputs are outside the build graph.

## Contributing another shot

Define poses in model coordinates. Keep the camera external to the actors.
Give the scene a `draw(canvas, source_frame)` entry point, register its interval
in the timeline and list any shared drawing helpers in the signature dependencies.
Keep random seeds stable across exposures. Exercise the shot at the first and
last frame and on both sides of each transition. Write a cold-start test
that draws a middle frame twice with an unrelated frame between the two.
