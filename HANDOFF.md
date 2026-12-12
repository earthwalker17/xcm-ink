# Production handoff · 0.1.0

All eight units for the private study are rendered. The public tree contains
the engine, tests, documentation and original landscape demo. Start at
[the production guide](docs/production.md) for the private inputs.

## Last verified run

- 876 frames at 1280 × 720, 30 fps. Duration 29.200 s. All 30 detected
  high-change landmarks aligned within the same frame.
- The first complete pass scored 0.95290 mean luma SSIM. Reducing paper
  displacement and preserving fine lines brought it to 0.97102. The final
  mean contour distance was 0.754 px. The crop and scale are documented in
  the guide. The most difficult exposure was the particle burst at frame 590.
- The AV master and soundtrack held identical stereo 24-bit PCM samples.
  The AAC edition measured −1.63 dBTP. All 13 cues have two language tracks
  in the sidecar exports and are painted into the movie.
- The final rendering process peaked at 149 MiB, excluding the encoder.
  All eight checksums passed a second invocation with resume enabled.
- A clean export of the public tree passed 16 tests and produced a byte-identical
  copy of the demo in the same environment without any private inputs.

## Continue a local edit

Keep the local cue, score, direction and drawing files. The original MP4 is
needed only for measurement, fitting and comparison. For a render-only change:

```sh
uv run xcm render --all --quality final --resume
uv run xcm audio
uv run xcm export
uv run xcm compare --all
```

The HTML proof is at `.local/report/index.html`. The previous full pass is
preserved under `.local/proof-v1/` on the production machine. Both contain
private material. Keep them out of version control.

For a future revision, first review dry-brush detail on very fast exposures
and local reconstruction under the former captions. The score is an instrumental
interpretation of a mixed track, including approximate pitches. The directional
controls modify fitted paths, without a reusable skeletal character model.
