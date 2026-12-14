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

The [Chinese pen](../../xcm/v2/lettering/brush.py) selects a hand for a
whole line. All 36 captions use the [running hand](../../xcm/v2/lettering/running.py).
The 174 distinct characters include the 26 from [the pilot](pass-a.md).
The [scrolls](../../xcm/v2/lettering/couplets.py) share those strokes and
add 19 more characters for the inscriptions. The
[title and paw seal](../../xcm/v2/lettering/titling.py) have their own
brush drawings. See [the two scales of writing](pass-b-plus.md#two-scales-of-writing)
for the dry ends and the negative cuts. A new line containing a character
absent from the running alphabet falls back to the
[display hand](../../xcm/v2/lettering/han.py)
and requires that character in the display inventory. The
[lettering tests](../../tests/v2/test_pen_lettering.py) flag a gap in
either inventory and check ink bounds and the bilingual fades.

To edit a running character, open [the stroke list](../../xcm/v2/lettering/script.py).
Each stroke starts with a nib angle in degrees followed by triples of x,
y and brush breadth in a 100-unit square. A cubic passes through the positions.
Pressure eases between knots as the nib turns. A short series of closely
spaced knots gives a turn time to pool. The final stroke of 之, for example,
presses into the foot before lifting at the right edge. The brush sweeps a
flattened, asymmetric tip between positions. The hulls have a common winding
so that overlapping ink fills cleanly. Set the advance, baseline offset and
wrist rotation in `SPACING`. Check counters at playback size.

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
