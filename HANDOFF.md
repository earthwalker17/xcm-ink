# Studio handoff

All 876 frames have been measured and fitted. The local drawing cache and
private cue, direction and score files are excluded from version control.
Full-resolution reels are in production. The most recent completed .mkv.json
identifies a resume point. From the workspace root run these commands in order.

    uv run xcm render --all --quality final --resume
    uv run xcm audio
    uv run xcm export
    uv run xcm compare --all

Open .local/report/index.html before publishing. Verify the Git object list,
the master stream lengths, cue count, true peak, source-free demo and the
remote commit. The reference video must stay out of all commits.
