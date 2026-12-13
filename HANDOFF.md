# Production handoff · 2026-12-13

## Widescreen edition

Software 0.2.0. The [V2 plan](docs/plans/v2.md), [architecture](docs/architecture.md)
and [shot list](docs/v2/production.md) cover the timing and design.
The approved [V1 production](docs/archive/v1.md) is preserved at `film-v1.0`.
Use [AGENTS.md](AGENTS.md) for session conventions.

The local V2 reference is `xcm-v2.MP4`. It stays ignored. The public film is
generated from the Python actors, scenery, score, lettering and timed direction
with no local production input. Source frames [100,3340) define the 3240 story
exposures. The last 102 exposures are an original end card. The film has 3342
frames at 30 fps and 5347200 stereo PCM samples per channel.

- Original V1 paths and commands remain in place. Never use unqualified V1
  render or export commands for the widescreen film.
- V2 reels and signatures live under `.local/v2/reels/`. Restart with
  `uv run xcm v2 build --resume`. The full V2 exports go to `output/v2/`.
- Use `uv run xcm v2 verify` for local stream checks. See the
  [reproduction guide](docs/v2/reproduction.md) for optional local comparisons.
- The upper and lower bands of the reference are excluded from the picture
  measurements. Inspect poses and transitions at normal speed, including the
  flash at the pond, the exchange in the village and the final burst of light.

## Integration checkpoint

All thirteen units are authored. Initial pose studies, the revised village
and firecracker proof, music and bilingual type have been inspected. The
first full render is in progress. The next milestone is to complete the
reels, export, check the encoded film and compare a fresh build. The V1
input and release fingerprints were checked before production.
