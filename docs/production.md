# Local production guide

Run commands at the repository root. The project was tested with CPython 3.11.15
on Windows 11, an i5-1035G1 and 7.6 GiB of system memory. FFmpeg and fonts
are system dependencies. Use `uv sync --frozen` to install the Python packages.

## Input contract

Keep your material inside the ignored `reference/` and `private/` directories.
The CLI has no downloader or upload step. The public profile assumes a 1280 × 720
BT.709 reference with 876 exposures starting at zero, 30 fps, and a calligraphic
caption band. The title at the end has a reserved area for a replacement credit.
To adapt a different edit, first update the timeline, caption region, and end card
layout, then revisit the timed effects.

1. Supply a locally authorized video as `reference/input.mp4`.
2. Transcribe and translate the caption cues in `private/transcription.json`.
   Use UTF-8 JSON, frame indices starting at zero and an exclusive end. For example:

   ```json
   [{"start": 0, "end": 75, "zh": "晚渡", "en": "Evening Crossing", "fade_out": 6}]
   ```

   For white stationary captions, `xcm glyphs` measures stable strokes across
   the cue and adds a `paths` list of closed outlines to `private/cues.json`.
   The path format is a fill bit followed by alternating x and y coordinates
   relative to the caption band. Check the resulting characters for missing
   strokes. For manually typeset cues, save the list directly as
   `private/cues.json` and omit `paths`. Use an empty array for no captions.
   The fitted caption shapes also define the matte for removing the old lettering.
   Changing a shape or a cue boundary requires re-fitting the affected drawings.
3. Write `private/score.json` using the event format below. The arrangement is
   authored by ear and by measuring the soundtrack. No source audio enters the synth.
4. Optionally supply `private/direction.json` with local pin and focus curves.
   Omitting it keeps the original fitted contours without the hand-tuned accents.

## Production sequence

```sh
uv run xcm analyze --input reference/input.mp4
uv run xcm glyphs --cues private/transcription.json
uv run xcm prepare
uv run xcm render --shot S06 --quality preview
uv run xcm render --all --quality final --resume
uv run xcm audio
uv run xcm export
uv run xcm compare --all
```

- **Analyze** records a local SHA-256 fingerprint, timestamps, luma changes,
  potential holds and dense flow statistics. The frame index preserves the
  source exposure rhythm. Motion measurements are diagnostic.
- **Prepare** repairs the lettering band and fits lightness and pigment isolines.
  It discards the decoded frame after producing each drawing. The file format
  stores channel, paint value, ring lengths and delta-coded fixed-point vertices.
  It contains no image planes. Load and edit a drawing with `xcm.paths.load`
  and `xcm.paths.store`. Points use 16 units per display pixel.
- **Render** reads the drawings, local cues, fonts and optional edit controls.
  You can disconnect the source at this point. Final ink coverage is drawn at
  twice the width and height, then downsampled. Color washes are drawn at delivery
  resolution. Diffusion runs in overlapping 512-pixel tiles, reduced to 256
  under memory pressure. Paper fibers share a seed and fixed coordinates.
- **Audio** builds a 24-bit PCM soundtrack with a deterministic noise seed.
  **Captions** can be run separately with `uv run xcm captions`.
- **Export** checks every reel and its inputs, concatenates RGB FFV1 frames,
  copies in the PCM track and encodes a separate BT.709 H.264 / AAC MP4.
- **Compare** needs the source again. If it moved, pass
  `--input reference/input.mp4`. Open `.local/report/index.html` locally.

### Checkpoints and resource limits

The eight units S01 through S08 cover frames 0–92, 93–140, 141–210,
211–308, 309–467, 468–584, 585–772 and 773–875. A, B and C are shorter
study ranges for the opening, portrait and light effects. Both prepare and
render accept `--shot`. A preview uses reduced coverage sampling and cannot
replace a final reel.

The fitting stage writes one atomic drawing per frame to `.local/drawings/`.
Use `prepare --resume` only after interruption with unchanged inputs. It skips
existing drawings. Start a fresh prepare after changing the source or fit logic.
The renderer skips a reel only if its input fingerprint and file digest match.
Rerun without `--resume` after changing system fonts or native libraries.
A partial reel is rebuilt from its first frame.

Use one heavy job at a time. The fitting and rendering stages check for at
least 8 GiB of free disk. Keep the working cache under 8 GiB by archiving
old proof sets outside the project. A typical run uses a few hundred MiB each
for drawings and reels. Keep the private cue sheet and score backed up.
The local proof report includes reference images and must stay private.

## Score and direction

A small original score for testing the private timeline:

```json
{
  "bpm": 96, "a4": 440, "seed": 27, "offset": 0.12,
  "strings": [[0, 5, [50, 57, 62], 0.7]],
  "zither": [[0, 74, 0.65, -0.2]],
  "flute": [[1, 2, 69, 0.8, 0.15], [3, 2, 74, 0.7, -0.12]],
  "effects": [["spark", 1.05, 1.2, 0.03, 0.25]]
}
```

A tick is an eighth note. Pitches are MIDI numbers, durations are in ticks and
the timing offset is in seconds. Velocity is a linear gain. Use a centered pan of
zero and keep effect pans within ±0.5. Available events are defined in
[the instrument methods](../xcm/sound.py).

| Track | Ordered values |
| --- | --- |
| flute | tick, duration, pitch, velocity, pitch bend |
| strings | tick, duration, pitch array, velocity |
| bass | tick, pitch, velocity |
| zither | tick, pitch, velocity, pan |
| kicks / claps | tick, velocity |
| hats | tick, velocity, open flag |
| effects | kind, start in seconds, length in seconds, level, pan |

Effects include impact, spark, rush, fall and cymbal. The synthesizer always
mixes onto the full video timeline. A short test score leaves a silent tail.

Direction tracks accept `pins` and `focus` arrays. Each entry has a `keys` array
with two or more increasing frame numbers. Pin rows are
`[frame, x, y, radius, dx, dy, rotation]` in pixels and small angles in radians.
Focus rows are `[frame, x, y, radius, sharpening]`. Use monotone cubic interpolation
between keys. Each track is inactive outside its first and last key.

## Typography and verification

English lettering uses locally installed Georgia Bold, Constantia Bold and Georgia.
DejaVu Serif is a fallback. Chinese captions can use measured outlines or an
installed Kai face. Fonts are not bundled. The editable ASS uses installed faces
and can differ from the burned-in lettering. The closing credit is drawn in the
movie. It is separate from the dialogue tracks.

Review every reported outlier in context. SSIM is measured on half-resolution
luma in the upper 560 source rows, or 448 on the end card, to exclude
intentional typography changes. Edge error is a clipped symmetric contour distance.
Feature offsets use round-trip optical flow on matched corners and exclude
failed matches. Timing uses local peaks in frame change. These are structural
measurements, not percentages of human-perceived similarity. The report also
checks decoded frame count, stereo sample rate, master sample count, presentation
times and true peak. The CSV files support further inspection.

The main limits are lost dry-brush specks, approximated areas behind lettering,
and the uncertainty of transcribing music from a mix with prominent speech.
Do not use the study profile to infer detail absent from a compressed reference.
