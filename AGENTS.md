# Working on XCM Ink

XCM Ink explores how far code can take an animated film, from editable drawings
and motion to sound and final delivery. Aim for expressive, coherent sequences
that hold up in motion and can be rendered again on the available hardware.
The public repository should also teach someone how the work was made.

## Start a session

1. Read [HANDOFF.md](HANDOFF.md) for the current state and next steps. Check
   `git status --short --branch` and inspect the relevant changes before editing.
   Preserve work that already belongs to the user.
2. Read [README.md](README.md) for the public experience and the
   [production guide](docs/production.md) for the current pipeline. Treat
   [the opening prompt](PROMPT.md) and [the first plan](docs/plans/v1.md) as history.
3. Follow the latest brief. Establish the intended audience, visual goal, input
   material, sound, timing, delivery format and review criteria for this edition.
   Resolve routine choices independently and explain consequential assumptions.
   Ask only when the answer affects the outcome and cannot be inferred safely.
4. Communicate with the maintainer in Chinese. Write code, comments, tests,
   documentation and commits in English. Preserve the intended languages of
   dialogue, subtitles, quotations and translations.

## Create and review

- Choose the technique that fits the shot. Keep timing, composition, motion,
  materials and musical events editable. A future film can use different visual
  styles, scene models, tools, frame rates, resolutions or lengths.
- For code-rendered work, generate the picture and sound from explicit scene
  and score data. Keep analysis separate from rendering. Do not hide source
  frames, sample grids, residuals or recordings in assets or code. Document
  what was measured, what was authored and what a fresh clone can reproduce.
- Prove the hardest motion, interaction or sound cue in a short test first.
  Review representative stills, real-time playback, transitions and audio sync.
  For a reference study, compare matched frames and inspect the worst outliers.
  For original work, review against the storyboard and the intended performance.
- Iterate on the visible or audible cause of a problem. Keep a before/after
  comparison locally. Explain the scope and limits of any reported metrics.
- Check memory, storage, codecs and fonts before a long run. On a constrained
  machine, serialize heavy jobs, stream frames, bound caches and adjust tiling
  or concurrency before reducing quality. Record seeds, dependencies and inputs.
  Checkpoint by shot and test recovery after an interrupted run.
- Isolate each production's sources, edits, caches and exports. Check actual
  write paths before starting a new project. Preserve previous approved masters
  and the inputs needed to rebuild them.

## Test and publish

- With the current toolchain, use `uv sync --frozen`, `uv run xcm doctor` and
  `uv run pytest -q` from the repository root. Exercise the affected CLI paths.
  Run `uv run xcm demo` when changes touch the public example or shared renderer.
  Check the actual encoded deliverable as well as the render previews.
- Keep sources, fitted artwork, private scores, fonts, reports, renders and
  credentials out of Git. Stage specific files. For approved public illustrations,
  check provenance, metadata and file size. Link externally hosted films from
  the README. Keep the public demo runnable without private files.
- Credit source material and distinguish software licensing from rights to
  artwork, characters, fonts and music. Publish only the requested artifacts
  to the agreed destinations.
- Make small, meaningful commits. Check staged diffs and outgoing history for
  unintended files. After a requested push, verify the remote branch tip.
- At milestones, refresh [HANDOFF.md](HANDOFF.md) with decisions, completed work,
  verification, limitations, local recovery paths and the next useful action.
  Keep edition-specific settings in production notes and plans. Keep this file
  focused on principles that survive a change of film.
