# Sound and bilingual lettering

## Score

The local reference is a single stereo mix with narration. Bass and treble
peaks helped locate changes of harmony. The [score](../../xcm/v2/music/score.py)
authors the instrumental lines, dynamics, voicings and effect timings in Python.
One event has a start, timbre, duration, MIDI pitch, gain and pan. Start times
are written on the film's source clock, then shifted by 100/30 seconds.
There are 1600 samples per output frame.

The opening has a D minor centre. Low strings and impacts give way to a lighter
pond interlude. A D, B-flat, C and F progression accompanies the village.
The final flight rises through B-flat, G, B-flat and C. The new credit resolves
the phrase. The arrangement is approximate, particularly under speech.

The [synthesizer](../../xcm/v2/music/studio.py) uses oscillators, changing
partials, decaying modes, filters, seeded noise, envelopes and stereo placement.
The two room responses have distinct early reflections. Convolution runs in
bounded blocks. A slow stereo gain curve and soft saturation leave headroom for
the AAC encode. No samples, extracted stems, lyrics or voice models are read.

## Pen lettering

The 36 [cues](../../xcm/v2/lettering/dialogue.py) have a source in point,
an exclusive out point and strings in both languages. The cue list drives
both burn-in and subtitle files. The translations preserve the pauses
between phrases and keep the names Nian and Sha consistent.

The [Chinese pen](../../xcm/v2/lettering/brush.py) turns the project's
[gesture alphabet](../../xcm/v2/lettering/han.py) into variable-width strokes.
[Latin letters](../../xcm/v2/lettering/roman.py) use constructed stems, bowls,
serifs and advance widths. These inventories cover the edit. New text may
require additional pen definitions. The pen paths are authored independently
of V1 and of installed fonts.

The text is drawn at high resolution, reduced, outlined and given a soft
charcoal shadow. The end card adds a second, drier ink treatment. Both the
movie and master include these drawings. SRT stores timing and text. ASS
allows editing in a subtitle program and uses player-selected typefaces, so
its visual appearance can differ. Disable an external track when playing the
already captioned movie to avoid a second set of subtitles.
