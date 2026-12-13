# Reproduction and review

[README](../../README.md) · [Architecture](../architecture.md) · [Shot guide](production.md)

## Clean build

Run from the repository root in a fresh checkout. Install uv and FFmpeg
with ffprobe. The producer used CPython 3.11.15, FFmpeg 8.0.1 and Windows 11.
The Qt Essentials dependency supplies the headless CPU rasterizer. A working
display, font pack and GPU are unnecessary. Network access is needed only
to retrieve the repository, toolchain and dependencies.

```sh
uv sync --frozen
uv run xcm doctor
uv run pytest -q
uv run xcm v2 build --resume
```

After installation you can use `uv run --frozen --offline xcm v2 build --resume`.
The V1 private input lines in the doctor output can be absent.
The full render takes substantially longer than playback. Use AC power and
enough storage for a reel set, a master and a release copy. Start with at
least 20 GiB free. Rendering checks for 8 GiB of remaining space between
batches. Keep one heavy job active at a time. Keep partial files and completed
checkpoints in the same working directory when resuming.

## Production controls

```sh
uv run xcm v2 list
uv run xcm v2 render --shot U08 --quality preview
uv run xcm v2 render --all --quality final --resume
uv run xcm v2 audio
uv run xcm v2 captions
uv run xcm v2 export
uv run xcm v2 verify
```

Each shot renders independently in `.local/v2/reels/`. A preview is a silent
MP4 and a final reel is an RGB FFV1 MKV. A partial reel is rebuilt from its
first frame. Resume checks the input signature and completed file digest.
Code, dependencies, quality and the edit interval contribute to the signature.
After changing native libraries or system architecture, rebuild without
`--resume`. The combined build always regenerates the score and sidecars.

| Local release in `output/v2/` | Contents |
| --- | --- |
| `XCM-Ink-V2.mp4` | H.264, 8-bit 4:2:0, BT.709 and AAC stereo |
| `XCM-Ink-V2-Master.mkv` | Lossless FFV1 RGB and PCM24 |
| `XCM-Ink-V2-Soundtrack.wav` | 48 kHz stereo PCM24 |
| `XCM-Ink-V2.zh.srt`, `XCM-Ink-V2.en.srt` | Plain Chinese and English cues |
| `XCM-Ink-V2.ass` | Editable two-language subtitle styles |

Verification checks the display timeline, stream tags, audio format, sample
count, matching PCM digests, subtitle counts and encoded true peak. It writes
`.local/v2/verification.json`. Compare decoded picture and PCM on the same
machine when testing a rebuild. Muxer identifiers can change the file hash
even when the streams match. Rasterization and floating point can differ
between systems.

## Optional private comparison

Only the following commands need a locally supplied copy of the same cut.

```sh
uv run xcm v2 analyze --input xcm-v2.MP4
uv run xcm v2 compare --input xcm-v2.MP4
```

Use `.local/v2/analysis/frames.csv` for the measured reference exposure changes
and `.local/v2/report/index.html` for the visual report. The latter contains
paired reference stills and must stay local.

The report compares all 3240 story frames. It maps release frame zero to
source frame 100 and leaves the new title outside the comparison. Both
pictures are reduced to a common 640 × 184 area representing source rows
48 through 415. This removes the upper platform marks and the lower edited
lettering. SSIM measures luma structure. The clipped symmetric edge distance
is expressed in source pixels. Feature statistics count successful tracked
corners. Low coverage limits their interpretation. An automatic timing
search compares three neighbouring exposures within ±3 frames of large changes.

Use the visual evidence to review timing and framing. The score can be low
for hand-authored differences in texture or high for a blank flash. The V1
score used a different edit, crop, resolution and drawing method.
