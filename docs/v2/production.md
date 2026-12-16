# Producing the widescreen edition

[Build guide](reproduction.md) · [Final cut](final.md) · [Motion](animation.md) · [Sound and lettering](sound.md) · [Supporting cast](pass-b.md) · [Ink and beasts](pass-c.md)

The director's field is 1280 × 540, the native size of the locally supplied
reference. Each axis doubles at delivery. The original file has 3439 display
frames and 48 kHz stereo sound. Its presentation timestamps deviate from
the 30 fps grid by less than 0.4 ms. We address the edit with integers.

A source-frame number names a point in the choreography. Subtract 100 to
get the corresponding zero-based output frame. The first subtitle begins
at 100 and the last one clears at 3332. The white-out reaches paper before
the next 3D scene emerges at 3359. We end the study at 3340 exclusive and
start the title there. The title extends the clock through 3441.

| Unit | Source frames, inclusive | Staging | Main program |
| --- | --- | --- | --- |
| U01 | 100–339 | Scroll motif, rotating ink and paired seeds | [Currents](../../xcm/v2/shots/current.py) |
| U02 | 340–509 | Two reaching skeletons, riverbed, grass and blossom | [River](../../xcm/v2/shots/river.py) · [Origins](../../xcm/v2/shots/origins.py) |
| U03 | 510–788 | Two clans converge and a warrior kneels | [Battle](../../xcm/v2/shots/battle.py) |
| U04 | 789–1123 | Violet smoke, Sha, beasts and falling towers | [Sha](../../xcm/v2/shots/sha.py) |
| U05 | 1124–1279 | Nian is thrown out of the sky | [Power](../../xcm/v2/shots/power.py) |
| U06 | 1280–1597 | White stroke, pond, eyelids and farmer | [Lotus](../../xcm/v2/shots/lotus.py) |
| U07 | 1598–2009 | Waking, plum tree, children and gifts | [Village](../../xcm/v2/shots/village.py) |
| U08 | 2010–2314 | Warm light passes through the pupil into a close-up | [Power](../../xcm/v2/shots/power.py) |
| U09 | 2315–2580 | Beast form and a frightened village | [Power](../../xcm/v2/shots/power.py) |
| U10 | 2581–2746 | Whisper, lanterns, reunion and spring scrolls | [Village](../../xcm/v2/shots/village.py) |
| U11 | 2747–3065 | Two scarlet spirals and fireworks | [Festival](../../xcm/v2/shots/festival.py) |
| U12 | 3066–3339 | Energy, radiant hair, charge and white-out | [Power](../../xcm/v2/shots/power.py) |
| U13 | 102 new frames | Brush lettering and unofficial study credit | [End card](../../xcm/v2/lettering/card.py) |

Units are recovery points. A cut can fall inside a unit. Study selections A,
B, C, D, E and F in the [timeline](../../xcm/v2/timeline.py) isolate the vortex,
combat, pond, healing, transformation and flight.

## What was observed

Visual review established the poses, silhouettes, palette, camera direction,
holds and key transitions. The subtitles were read and timed against the
local picture. The score draws on pitch peaks and changes of orchestration
in the mix. There is no inference or analysis step at build time.

## What was authored

The actors, scenery, moving strokes, effects, lettering, English translation,
musical events, synthesis and closing sequence are editable Python programs.
The original 540-line footage contains compression and fine details that the
program cannot recover. Drawing a clean outline at double size is an artistic
choice. Fast movement, crowds, foreground occlusion, dry strokes and subtle
facial changes remain the most demanding areas.
