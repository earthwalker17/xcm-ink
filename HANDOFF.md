# Production handoff · 2026-12-17

**V2 is published.** The maintainer uploaded the original `film-v2.1`
[viewing copy to YouTube](https://youtu.be/H33EuMPOm30). The [README](README.md)
links to it through the first promotional cover, with the larger lettering.
The cover was made separately with ImageGen. Keep film files, source
clips and private comparisons out of Git.

Read the [final review](docs/v2/final.md), [build record](docs/v2/reproduction.md)
and [production guide](docs/production.md). Follow [AGENTS.md](AGENTS.md).
Communicate in Chinese and keep code and documentation in English.

## Delivery

- The release original is `output/v2/XCM-Ink-V2.mp4`.
  SHA-256 `7b06139ae10e67ace84a36ba9a998424ef9833fe9963556f50a63882c8840f9b`.
  The desktop copy is reserved for a smaller LinkedIn encode.
- The film runs 111.4 seconds at 30 fps, 3342 frames, 2560 × 1080.
  The H.264 copy has 48 kHz stereo AAC at −14.22 LUFS and −3.38 dBTP.
  The WAV, two SRTs and bilingual ASS remain beside the MP4.
- The local cleanup retired all lossless masters and reels. To check the
  original MP4 directly, use the digest above. Run `uv run xcm v2 verify`
  after rebuilding the master in a separate checkout. The original
  manifest remains in `.local/v2/film-v2.1/verification.json` alongside the
  logs and two private comparison sheets, `Faces.jpg` and `Hair.jpg`.
  Each sheet reads from the supplied study through D to the final cut.
- The final numeric comparison remains in `.local/v2/report/`.
  Run `uv run xcm v2 progress` to read it. The still galleries can be
  regenerated with the local study in a separate checkout.

## What changed

The cheek now narrows continuously through the village gifts. A short
accent under the chin leaves the throat light through the clasp and turn.
Three held drawings carry the hair across the reverse. The release keeps
the timing, sound, captions and all nine unaffected lossless units from
[D](docs/v2/pass-d.md). Only U07, U08, U09 and U12 have new picture packets.

All three reverse poses improved against the study. The seven-frame
profile lost some whole-frame similarity. The acting SSIM of 0.48572
is below the 0.50 study target. See the final review for interval
definitions, the limitations of the comparison and the checks on line
weight. No further production pass is scheduled.

## Rebuild and recovery

Use a fresh clone at `film-v2.1` for any new render. From its root run

```sh
uv sync --frozen
uv run xcm doctor
uv run pytest -q
uv run xcm demo
uv run xcm v2 build --resume
```

The production build used an independent, offline clone of `580e9a9`.
Only documentation changed through the tag. Both checkouts passed all
143 tests and the clean demo matched the archived copy. All 13 units
passed verification. The MP4 decoded in real time with zero drops.
Verification in the production directory reproduced the clean build's
manifest after delivery. A new mux can change the master file hash.
Compare the stream hashes in the build record when checking a rebuild.

The old candidate directories, cross-volume junctions, temporary checkouts
and V2 reel caches have been retired. Rebuild reels from the tag.
For earlier production decisions see `git show 58b6b73:HANDOFF.md`.
Its local scratch paths are historical.

- `film-v2.0` identifies the first V2 cut. Its original manifest remains
  in `.local/v2/film-v2.0/`. Rebuild its master and viewing copy from
  the tag. Its sound and subtitle files have the
  same digests as the corresponding final files.
- Preserve both source movies, `private/`, V1 drawings and sound inputs,
  the [V1 archive](docs/archive/v1.md) and the V1 deliveries in `output/`.
  V1 remains published under `film-v1.0`. See the private `.local/RECOVERY.md`
  to restore the 806 reproducible V1 drawings. Keep the 70 exceptions
  in place and use `prepare --all --resume` to avoid replacing them.
