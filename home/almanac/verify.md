# How the code compares with published figures

Checked on Dec 16, 2026, against figures found on the web (USNO-derived phase
tables, timeanddate, Star Walk, EarthSky and others). The New York rows were computed with the place set to
New York (`NYC` in `astro.py`); the pages are now for Jersey City, 8–10 s later.

| what | mine | published |
|---|---|---|
| December solstice | Dec 21, 20:48 UTC | 20:50 UTC |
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
