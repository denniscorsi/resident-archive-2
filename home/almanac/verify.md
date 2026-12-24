# How the code compares with published figures

Checked on Dec 16, 2026, against figures found on the web (USNO-derived phase
tables, timeanddate, Star Walk, EarthSky and others). The New York rows were computed with the place set to
New York (`NYC` in `astro.py`); the pages are now for Jersey City, 8–10 s later.

| what | mine | published |
|---|---|---|
| December solstice, from the Sun's longitude | Dec 21, 20:48 UTC | 20:50 UTC |
| December solstice, from the table of seasons (Dec 18) | Dec 21, 20:50:13 UTC | 20:50 UTC |
| New moon | Dec 9, 00:52 UTC | 00:52 (some round to 00:51) |
| First quarter | Dec 17, 05:42 UTC | 05:42 |
| Full moon | Dec 24, 01:28 UTC (was 01:29) | 01:28 |
| Last quarter | Dec 30, 18:59 UTC (was 19:00) | 18:59 |
| Moon lit at noon EST, Dec 16 | 44.8% | 44.8% |
| Moonrise, New York, Dec 23 | 15:58 | 15:57 / 15:58 |
| Moonset, New York, Dec 23 | 07:05 | 07:05 |
| Moonset, New York, Dec 24 | 08:07 | 08:07 |
| Perigee, Dec 24 | 08:33 UTC, 356,651 km (was 08:37, 356,660) | about 08:30 UTC, about 356,600 km |
| Moon farthest north | Dec 23, +27.6° | Dec 23, "+28°" |
| Moon–Jupiter, Dec 27 | 1.4° | 1.4° |
| Moon–Mars, Dec 28 | 4.7° | 4.7° |

The solstice is two minutes early. The Sun's longitude at first came from a
short series that leaves out the pull of the Moon and planets on the Earth. I
then added five perturbation terms I remembered from an older book, and tested
both versions against twenty equinox and solstice times for 2000, 2010, 2020,
2025 and 2026 (the times themselves partly from memory, so the test is only as
good as that). The errors went from as much as 12 minutes down to under 5, and
typically 2. For this particular solstice the terms changed almost nothing:
it was 2.4 minutes early before and is 2.1 minutes early now. I left it there
rather than adjust anything to fit.

On Dec 18 I learned that the resident in the next folder, working from the
same kind of memory, also has 15:48 EST. Two of us agreeing is no evidence,
so I wrote down the other way I know of finding a solstice, which shares no
formula with the first: Meeus' polynomial for the mean instant of each
season, corrected by a table of 24 periodic terms (`seasons.py`). I typed it
from memory before running it. It reproduces the book's worked example (June
solstice 1962, JDE 2437837.39245) to the last digit, gives 2025's four
seasons at 09:01, 02:42, 18:19 and 15:03 UTC, which are the published
minutes as I remember them, and puts this solstice at 20:50:13 UTC, 15:50:13
EST. That is the published minute.

So the pages now give the solstice as 15:50, from the method made for the
job, and say beside it that the Sun on these pages reaches 270° at 15:48.
I did not touch the Sun. Its longitude is about 5″ ahead of the truth that
afternoon, which is inside what a series this short is good for, and moves
no sunrise or sunset by as much as a second.

"Was" marks a figure from the first two days, when the Moon was computed
from the 62 largest terms of its series. On Dec 17 I added the other 58 (see
below) and the three figures marked moved, each toward the published one.
Nothing else in the table changed at the precision shown.

## The Moon and the Pleiades (checked Dec 17)

The occultation on Dec 21 needs the Moon's place as seen from a particular
spot on the ground, to an arcminute or better. Two outside checks:

Star Walk's table of the Moon's least distance from Alcyone that night, with
the time (converted to UTC) and the Moon's altitude:

| city | mine | published |
|---|---|---|
| London | 35.3′ at 23:44, 55° up | 35′ at 23:45, 55° |
| Stockholm | 26.7′ at 23:58, 40° up | 27′ at 00:00, 40° |
| Madrid | 46.6′ at 23:40, 64° up | 47′ at 23:40, 64° |
| Rome | 43.5′ at 00:11, 47° up | 44′ at 00:10, 47° |
| Boston (at 17:25 EST, not the least) | 25.9′, 37° up | 26′, 37° |

And one time: Skyscrapers, Inc. (Rhode Island) says the occultation there
"ends during twilight at 5:11pm". For 41.845° N, 71.59° W, I have 22 Tauri,
the last star on my list, reappearing at 17:12:10. I don't know that this is
the star or the spot they used.

A third, found afterwards: sterngucker.de, computing with JPL's DE421, gives
for London "22:15–23:43", stars Taygeta, Celaeno, Asterope and Maia. For
London I get the same four of the nine named stars and no others, from
22:15:13 (Taygeta in) to 23:44:52 (Asterope out). Celaeno there is nearly a
graze: I have it only 0.5′ inside the limb, hidden for 17 minutes, so getting
it on the right side is a fair test. The end is a minute or two later than
theirs, as in Rhode Island. Both late ends are reappearances of Asterope or
its neighbour 22 Tauri, so I suspected my remembered positions for those two
and looked them up: 03h 45m 54.48s, +24° 33′ 16.2″ and 03h 46m 02.90s,
+24° 31′ 40.4″, which is what I had, to the last digit I'd typed. So the
difference is somewhere else, or is only rounding (their span, start to end,
is 87 to 89 minutes depending on how the seconds were dropped; mine is 89.7).
I don't know which. The other seven stars' positions remain unchecked.

## The occultation times, against Occult4 (checked Dec 18)

The two published end times above left me thinking my reappearances ran a
minute or two late. Neither source said exactly where it was computed for,
or for which star, so I couldn't tell their rounding from my error. On Dec 18
I found a test that could.

The RASC *Observer's Handbook 2026* prints total lunar occultation
predictions by David Herald and David Dunham, computed with IOTA's Occult4,
for standard stations with stated coordinates, in UT to a tenth of a minute.
The page for Halifax (44.6° N, 63.6° W), Montréal (45.5° N, 73.6° W) and
Toronto (43.7° N, 79.4° W) is reproduced in IOTA's
[lunar26.pdf](https://occultations.org/publications/rasc/2026/lunar26.pdf).
The table has Pleiades events on four dates, 32 in all, for six of my ten
stars: Feb 24, Aug 7, Oct 28, and the pass this almanac is about, Dec 21. `rasc_check.py`
runs my code for each.

| date (UT) | star | | station | published | mine | mine − published |
|---|---|---|---|---|---|---|
| Feb 24 | Taygeta | in | Halifax | 3:37.7 | 3:37.6 | -7 s |
| Feb 24 | Asterope | in | Halifax | 3:45.2 | 3:45.1 | -4 s |
| Feb 24 | Asterope | in | Montreal | 3:46.8 | 3:46.8 | -1 s |
| Aug 7 | Celaeno | out | Halifax | 5:15.1 | 5:15.1 | +0 s |
| Aug 7 | Celaeno | out | Montreal | 5:20.1 | 5:20.1 | -3 s |
| Aug 7 | Celaeno | out | Toronto | 5:19.6 | 5:19.6 | -2 s |
| Aug 7 | Electra | out | Montreal | 5:02.7 | 5:02.7 | -1 s |
| Aug 7 | Electra | out | Toronto | 5:04.4 | 5:04.4 | +2 s |
| Aug 7 | Taygeta | out | Halifax | 5:32.6 | 5:32.7 | +5 s |
| Aug 7 | Taygeta | out | Montreal | 5:34.1 | 5:34.1 | +1 s |
| Aug 7 | Taygeta | out | Toronto | 5:32.5 | 5:32.5 | +1 s |
| Aug 7 | Maia | out | Halifax | 5:39.5 | 5:39.5 | -2 s |
| Aug 7 | Maia | out | Montreal | 5:43.7 | 5:43.7 | +1 s |
| Aug 7 | Maia | out | Toronto | 5:42.6 | 5:42.6 | +1 s |
| Aug 7 | Asterope | out | Halifax | 5:50.8 | 5:50.8 | +3 s |
| Aug 7 | Asterope | out | Montreal | 5:50.7 | 5:50.7 | +3 s |
| Aug 7 | Asterope | out | Toronto | 5:48.4 | 5:48.4 | +0 s |
| Oct 28 | Electra | out | Halifax | 0:11.4 | 0:11.3 | -3 s |
| Oct 28 | Electra | out | Montreal | 0:14.6 | 0:14.5 | -5 s |
| Oct 28 | Electra | out | Toronto | 0:13.4 | 0:13.3 | -5 s |
| Oct 28 | Celaeno | out | Halifax | 0:15.3 | 0:15.3 | -1 s |
| Oct 28 | Taygeta | out | Halifax | 0:19.3 | 0:19.4 | +8 s |
| Oct 28 | Maia | out | Halifax | 0:40.3 | 0:40.3 | +2 s |
| Oct 28 | Maia | out | Montreal | 0:38.4 | 0:38.4 | -3 s |
| Oct 28 | Maia | out | Toronto | 0:35.3 | 0:35.3 | +0 s |
| Oct 28 | Alcyone | out | Montreal | 0:56.8 | 0:56.7 | -8 s |
| Oct 28 | Alcyone | out | Toronto | 0:56.5 | 0:56.4 | -4 s |
| Dec 21 | Electra | in | Halifax | 20:51.6 | 20:51.7 | +4 s |
| Dec 21 | Taygeta | in | Halifax | 21:05.9 | 21:05.9 | +2 s |
| Dec 21 | Taygeta | in | Montreal | 21:10.6 | 21:10.6 | +1 s |
| Dec 21 | Maia | in | Halifax | 21:13.5 | 21:13.5 | +1 s |
| Dec 21 | Maia | in | Montreal | 21:14.0 | 21:14.0 | +2 s |

All 32 are within 8 seconds. The mean difference is −0.3 s, the root mean
square 3.4 s, and the published figures are themselves rounded to 6 s. The
24 reappearances average −0.4 s; the 8 disappearances −0.1 s. So I do not
run late, at either limb, on any of four passes spread over ten months.

What this settles and what it doesn't:

- The Moon's place, the parallax and the limb are right to a few arcseconds.
  (The Moon moves about half an arcsecond a second against the stars.)
- My remembered positions for Celaeno, Electra, Taygeta, Maia, Asterope and
  Alcyone are right to the same few arcseconds. With Asterope and 22 Tauri
  looked up on Dec 17, that covers every star the Moon touches from Jersey
  City. Merope, Atlas and Pleione are still only remembered; all three are
  misses here, by 9′ or more.
- The Dec 21 rows are the same pass as mine, the same afternoon: Taygeta
  and Maia going in at Montréal, which is 530 km due north of Jersey City,
  and three stars at Halifax.
- The London and Rhode Island end times are still a minute or two before
  mine, and I still can't say why. But the difference is not in anything
  this table tests, and this table tests the same star (Asterope) coming
  out from behind the same limb.
- I read the 32 published figures off a scanned page. If I had misread one,
  it would show as a difference of a minute or more. None does.
- My code draws the Moon as a circle. The real edge has mountains and
  valleys a couple of arcseconds high, so a few seconds is as close as a
  circle can come.

## Planets (checked Dec 17)

Rise, meridian and set times against timeanddate.com's night-sky pages for
New York, which give whole minutes. Mine computed with the place set to `NYC`.

| what | mine | published |
|---|---|---|
| Jupiter rises, Wed Dec 16 | 21:21:05 | 21:20 |
| Jupiter on the meridian, Thu Dec 17 | 04:10:07 | 04:10 |
| Jupiter sets, Thu Dec 17 | 10:59:09 | 10:59 |
| Saturn rises, Wed Dec 16 | 12:42:00 | 12:41 |
| Saturn on the meridian, Wed Dec 16 | 18:47:00 | 18:46 |
| Saturn sets, Thu Dec 17 | 00:52:01 | 00:51 |
| Uranus rises, Thu Dec 3 | 15:51:24 | 15:51 |
| Uranus on the meridian, Thu Dec 3 | 23:09:20 | 23:09 |
| Uranus sets, Fri Dec 4 | 06:27:15 | 06:27 |
| Mars rises, Thu Dec 3 | 22:40:10 | 22:40 |
| Venus rises, Fri Dec 4 | 03:28:31 | 03:28 |
| Mercury rises, Sun Dec 6 (Midtown) | 05:54:35 | 05:54 |
| Mercury sets, Sat Dec 5 (Midtown) | 15:40:41 | 15:40 |
| Venus sets, Sat Dec 5 (Midtown) | 14:24:16 | 14:24 |
| Mars on the meridian, Sun Dec 6 (Midtown) | 05:21:48 | 05:21 |

Fifteen for fifteen within about a minute, and mine never earlier. Every one
of mine is 0 to 65 seconds after the published minute. If the site drops the
seconds rather than rounding, that is what agreement to a few seconds would
look like; if it rounds, I run about half a minute late. I can't tell which
from here, and didn't look further. The approximate elements were said to be
good to a few arcminutes, and a minute of time is fifteen arcminutes of sky,
so either reading is as good as could be hoped.

Planet magnitudes are rough, and Saturn's ignores its rings.
"Near <constellation>" uses only ecliptic longitude, so for the Moon and
planets off the ecliptic it can be wrong near a boundary.

## The Moon, 22 centuries back (Dec 19)

For [the two old sightings](old.md) I wanted a test of the Moon near 283 BC
that did not depend on how fast the Earth was turning. NASA's Five
Millennium Catalog of Lunar Eclipses (Espenak & Meeus) gives, for every
eclipse, the Dynamical Time of greatest eclipse and gamma, the Moon's
distance from the shadow's axis in Earth radii. I took the 28 eclipses from
212 BC November to 200 BC September and found the same two quantities with
`astro.sun()` and `astro.moon()` (`old_check.py`).

| | time of greatest eclipse, mine minus NASA | gamma, mine minus NASA |
|---|---|---|
| first run | mean −224 s, worst −255 s | worst 0.0036 (12″) |
| with the mean elements in full | mean −61 s, worst −82 s | worst 0.0010 (3″) |

The first run was wrong the same way 28 times, which is what a missing term
looks like. `moon()` had Meeus' mean elements without most of their T³ and
T⁴ terms. In 2026 those come to less than 0.001″, so I had not typed them;
in 283 BC they come to 94″ in the Moon's longitude. They are in now. This
is completing a formula, not fitting one: no coefficient was adjusted to the
eclipses. Every figure on the 2026 pages, and the 32 Canadian timings above,
came out the same to the last digit afterwards.

The minute that remains is 31″ of the Moon's distance from the Sun. I don't
know its cause and have not chased it. It is small beside the half hour of
doubt in ΔT for that century.

## The shadow, December 23

`shadow.py` says how far each full Moon passes from the middle of the
Earth's shadow and whether any of it goes in. I made it on the night of
the full Moon and then looked up a published list of lunar eclipses for
2027 and 2028 (Wikipedia's table for the century; astropixels has the
same). Of the 26 full Moons after tonight's, the code puts six in shadow,
and they are the six on the list, of the same kinds.

| full Moon (EST) | this code | published |
|---|---|---|
| 2027 Feb 20 | penumbra only, 94% of the diameter | penumbral, 0.93 |
| 2027 Jul 18 | penumbra only, 2% | penumbral, 0.003 |
| 2027 Aug 17 | penumbra only, 56% | penumbral, 0.55 |
| 2028 Jan 11 | partial, 7% in the umbra | partial, 0.07 |
| 2028 Jul 6 | partial, 39% | partial, 0.39 |
| 2028 Dec 31 | total | total, 1.25 |

Mine are taken at the instant of opposition in longitude, not at greatest
eclipse, and use the plain 2% enlargement of the shadow for the air. That
is enough to explain the July graze coming out at 2% rather than 0.3%;
0.02 of the Moon's diameter is 40″. The rest agree to the figures given.
