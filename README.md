# XCM Ink

A short film you can read, edit and render in Python. XCM Ink explores how
brush pressure, layered drawings, timed poses and a synthesized orchestra
can carry an ink-wash story on a laptop CPU.

**[Build the film](#build-the-film) · [See how a shot works](docs/v2/animation.md) · [Architecture](docs/architecture.md) · [Original request · 中文 / English](PROMPT.md)**

![A boat crosses pale water beneath birds and a vermilion sun](docs/evening-crossing.webp)

*Evening Crossing*, frame 83 of the original [landscape demo](xcm/demo.py).
The renderer creates the layers from scratch. The illustrations in this
README are documentation only.

## Build the film

V2 is a widescreen study of the ink sequence in *Boonie Bears: The Hidden
Protector* (《熊出没·年年有熊》). A clean checkout contains the drawings
as Python instructions, the animation, 36 bilingual cues, the lettering
and a complete instrumental score. The build requires no reference movie,
production cache, installed typefaces, music samples or web service.

**[The final cut · film-v2.1](docs/v2/final.md)** shows how a change to the
cheek carries from a distant handoff into a close-up, then how three
drawings turn a head of hair into a sweep of ink. The release tag fixes
the drawing and score used to make the upload copy.

Follow Nian from
[the pupil to the closed fist](docs/v2/pass-a.md), through
[her other appearances](docs/v2/pass-a-plus.md) and into
[the village](docs/v2/pass-b.md). The same running hand now covers every
Chinese caption. See [the B+ review](docs/v2/pass-b-plus.md) for the
pond poses, hand animation and the new closing calligraphy.
[Pass C](docs/v2/pass-c.md) follows the ink into the opening symbol,
builds a turning face from cross sections and stages the beasts in
the ruined city and the final charge. [Pass C+](docs/v2/pass-c-plus.md)
shows how the profile catches the light, how the teeth turn in depth
and how the paws bear weight. [Pass D](docs/v2/pass-d.md) follows a brush
from a dry cheek line to the edge of a glowing cloud. Try the
[short drawing example](docs/v2/animation.md#from-a-centre-line-to-a-brush-mark)
to see how pressure, pigment and split hairs work together.

Install [uv](https://docs.astral.sh/uv/) and put FFmpeg and ffprobe on PATH.
Use an FFmpeg build with FFV1, libx264 and AAC. The locked environment uses
CPython 3.11. Windows 11 is the production platform.

```sh
git clone https://github.com/earthwalker17/xcm-ink.git
cd xcm-ink
git switch --detach film-v2.1
uv sync --frozen
uv run xcm doctor
uv run xcm v2 build --resume
```

Open `output/v2/XCM-Ink-V2.mp4` for the **2560 × 1080, 30 fps, 111.4 second**
film. The build also writes an RGB lossless master, 24-bit stereo soundtrack,
Chinese and English SRTs and an editable ASS file. The command can take a long
time on a laptop. Rerun it to reuse complete, verified reels. Reserve at least
20 GiB of free space to start.

For a quick look, render just the eye and healing-light study.

```sh
uv run xcm v2 list
uv run xcm v2 render --shot D --quality preview
```

Open `.local/v2/reels/D.mp4`. Use `--shot U08` to include the entire
pupil pullback and the turn after the fist closes. Shot previews are silent.
For the original five-second landscape above run `uv run xcm demo` and open
`output/Ink-Demo.mp4`. Run the test suite with `uv run pytest -q`.

## Inside the production

- [Edit and shot guide](docs/v2/production.md) links the source-frame clock to
  the finished film, including the new end card.
- [Drawing and motion](docs/v2/animation.md) explains the brush model, camera,
  Nian's expressions and the paper treatment.
- [Sound and lettering](docs/v2/sound.md) follows a note from score to PCM
  and a subtitle from text to brush strokes.
- [Reproduction and review](docs/v2/reproduction.md) describes clean builds,
  checksums, recovery, private reference comparisons and known differences.
- [V2 plan](docs/plans/v2.md) and [current handoff](HANDOFF.md) document
  production decisions and verification.

The source clip guided shot composition, sparse pose keys, language, musical
direction and timing. A programmer can change the gestures, instruments or
camera without retrieving that clip. The redrawn crowds, animal turns and
effects are interpretations. The original performance is more intricate.

## Two editions

| Edition | How it draws | Fresh checkout |
| --- | --- | --- |
| V2 · 3342 frames | Parametric actors, procedural scenes, authored score and pen lettering | Complete film |
| [V1 · 876 frames](docs/archive/v1.md) | Contours fitted to individual exposures with local controls | Demo and tests. Full V1 requires private materials |

### Watch the published V2 study

[![V2 YouTube cover — Can Code Paint?](docs/youtube-thumbnail-v2.jpg)](https://youtu.be/H33EuMPOm30)

[Watch V2 on YouTube](https://youtu.be/H33EuMPOm30) · 2560 × 1080 · 111.4 seconds.
At 1:14, watch Nian turn into a sweep of ink. The [final cut notes](docs/v2/final.md)
explain how three drawings carry the turn. The cover is a separate
promotional illustration made with OpenAI ImageGen.

### Watch the published V1 study

[![V1 YouTube cover — 876 frames in Python](docs/youtube-thumbnail.jpg)](https://youtu.be/x8lOpmxyVqc)

[Watch V1 on YouTube](https://youtu.be/x8lOpmxyVqc) · 1280 × 720 · 29.2 seconds.
Its [historical plan](docs/plans/v1.md), [production guide](docs/production.md)
and [recovery notes](docs/archive/v1.md) remain available. The cover is a
promotional illustration made separately from the animation.

## Attribution and licensing

This is an unofficial AI-assisted experiment in procedural animation and sound.
The V1 study used [the official short clip](https://www.bilibili.com/video/BV1Y3PXz8EB2/).
V2 studies a longer, locally supplied excerpt from the same film. This project
has no affiliation with, sponsorship from or endorsement by Fantawild Animation.

The original film, characters, artwork and associated intellectual property
belong to Fantawild Animation and their respective rights holders. Music and
recordings belong to their respective rights holders. No source footage or
recordings are distributed here.

The [MIT license](LICENSE) covers the original software and original demo.
It grants no rights to the underlying film, characters, dialogue, music,
typefaces or derived artwork. Dependencies retain their own licenses. Check the
relevant permissions before redistributing film-related material.
