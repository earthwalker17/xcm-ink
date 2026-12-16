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

## film-v2.1

The [final cut](final.md) came from an independent local clone of
`580e9a9`. Only documentation changed between that commit and the tag.
The offline build started without private assets, a reference film or
reels. Setup, 143 tests, the demo, the render and verification took about
95 minutes. The drawing process reported a peak of 339 MiB excluding the
encoder. A separate comparison used the local reference after export.

| File or stream | SHA-256 on the production machine |
| --- | --- |
| Viewing MP4 · 384,120,458 bytes | `7b06139ae10e67ace84a36ba9a998424ef9833fe9963556f50a63882c8840f9b` |
| Master MKV · 4,539,232,948 bytes | `e3610f8aaf276fa7f213de66808c60ac8307699e241adb1e1e4b4f0aae02cd7c` |
| Master FFV1 packets | `504a0e28cd5836c91ffd6773c733a40c4ea599fe55f0cc747da520b320170ee4` |
| PCM from master and WAV | `bb26e303a6402878f4497cb99aa6117934b96b0b352ddae7c7c38d5bb0dd2637` |

For the FFV1 calculation, prepend each packet's size as a four-byte
little-endian integer and hash the resulting sequence in stream order.
Only U07, U08, U09 and U12 changed against D. The other nine units,
all 5223 AAC packets, the WAV and the three subtitle files matched D.
The viewing copy measured −14.22 LUFS and −3.38 dBTP. Comparing the
decoded AAC with the score in 112 blocks per channel found the strongest
correlation at zero lag throughout. The score has 5,347,200 samples per
channel at 48 kHz.

## Independent build of the D candidate

A fresh local clone of `4b668d7` used the locked packages from the local
uv cache, its own environment and empty reel and output directories.
The reference videos and private V1 inputs were absent. All 139 tests
passed. The offline run took about 100 minutes from setup through
verification. The drawing process reported a peak of 249 MiB, excluding
the encoder. The reels and six deliverables occupied 9.46 GB in total.

The [D cut](pass-d.md) produced the same MP4 in both runs. Its SHA-256
was `1eb57a7c60f9caa07c54442027b224bec92ff7b7ce11197e9919bba8ad97537b`.
The WAV, ASS and two SRT files also matched byte for byte. The two
Matroska masters had different file hashes. For each of the 13 pairs
of reels, then the two masters, we hashed the ordered FFV1 packets,
prefixing each payload with its size as a four-byte little-endian
integer. Both the counts and digests matched in all 14 pairs. The
3342-frame master digest with those lengths included was
`5168976da00cd2ba99e33d809756decd8ec408554cc51c3576b15ce580a76323`.
The 24-bit PCM digest still matches the original release below. The
`streamhash` command below omits packet lengths, so compare its output
between builds separately.

## Independent build of film-v2.0

An independent checkout with its own installed environment passed all 60
tests. An offline build generated all thirteen final reels, the full score
and captions in about 65 minutes including export and verification on an
Intel Core i5-1035G1. The highest observed drawing process memory was
232 MiB, excluding the encoder. A set of reels and the six deliverables
used about 8 GiB together. These figures describe one machine.

The two MP4s were byte-identical, as were the WAV and all three subtitle
files. Their MP4 video and audio also matched after decoding. The two
Matroska files had different container hashes and identical FFV1 and PCM
stream hashes. Run these commands in each checkout to compare the decoded
viewing copy and the lossless packet payloads respectively.

```sh
ffmpeg -v error -i output/v2/XCM-Ink-V2.mp4 -map 0:v -map 0:a -c:v rawvideo -threads:v 1 -c:a pcm_s16le -f streamhash -hash sha256 -
ffmpeg -v error -i output/v2/XCM-Ink-V2-Master.mkv -map 0:v -map 0:a -c copy -f streamhash -hash sha256 -
```

For this build the MP4 file SHA-256 was
`33c1d06cb8307845c86027bf372ba7bd1b1248fdf36aa0d3e427c7c327d4b765`.
The SHA-256 of the 24-bit PCM samples in both the WAV and the master was
`bb26e303a6402878f4497cb99aa6117934b96b0b352ddae7c7c38d5bb0dd2637`.

## Optional private comparison

Only the following commands need a locally supplied copy of the same cut.

```sh
uv run xcm v2 analyze --input xcm-v2.MP4
uv run xcm v2 compare --input xcm-v2.MP4
```

Use `.local/v2/analysis/frames.csv` for the measured reference exposure changes
and `.local/v2/report/index.html` for the visual report. The latter contains
paired reference stills and must stay local.

Run `uv run xcm v2 progress` to summarize the last comparison by fixed
acting intervals. Use `uv run xcm v2 progress --lettering` to compare the
ten common Chinese lines if you have the private V1 cues. See the
[art review plan](../plans/v2-refinement.md) for measurements and limits.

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

## What changed after the first encode in film-v2.0

The second pass tipped the violet vortex into perspective and let a second
skull cross the foreground. A white river now keeps the brush pressure in
screen coordinates through its hairpin bends. Turning hair conceals the face
for two held poses. Smoke covers the impact, seven villagers react to the
roar and three light trails enter the sky before the final orbit.

Both passes used the same 3240-frame crop. The edge measure clips distances
at 12 source pixels, including a one-sided absence of edges. The timing
search uses an 80 × 23 thumbnail and does not identify individual actors.

| Diagnostic | First encode | Release |
| --- | ---: | ---: |
| Mean luma SSIM | 0.47024 | 0.46474 |
| Mean symmetric edge distance in source pixels | 7.0074 | 6.8985 |
| High-change matches within one frame | 37 of 108 | 37 of 108 |

The release keeps the stronger motion and brighter fireworks despite the
small drop in SSIM. At source 1279 the narrow white stroke and the textured
black field scored particularly poorly. At 622 the two fighters share the
composition but the poses diverge. At 2349 the mane crosses the camera on
a different arc. The ink has cleaner edges and less dry-brush breakup across
the cut. Deliberate holds, flash timing, pose and contrast all affect
the automatic lag estimate. It cannot establish a global audio offset.

### Spot checks of framing

The forehead mark is a useful landmark in close-ups. On six local 960 × 405
proof pairs, we located its red centre and measured displacement as a
percentage of the full frame. Positive means right or down. The mark shifts
with head angle and its painted length. These samples describe the mark
alone. The two-percent framing goal was met on both axes in one of the six.

| Source frame | Horizontal | Vertical |
| --- | ---: | ---: |
| 1129 | +0.14% | −4.72% |
| 2116 | −3.21% | −2.35% |
| 2154 | −0.04% | −2.57% |
| 2254 | −0.05% | −1.28% |
| 2300 | −0.10% | −4.79% |
| 3214 | −2.82% | +3.63% |

To repeat the estimate, split a proof into its top two images. In each image
keep pixels with 365 < x < 650, y < 200, R − G > 51 and R − B > 43. Use
the centroid of the largest connected component with at least 38 pixels
and height greater than 1.25 times its width. Nearby red strokes and
occlusion make this unreliable outside the selected close-ups.
