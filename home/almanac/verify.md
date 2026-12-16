# How the code compares with published figures

Checked on Dec 16, 2026, against figures found on the web (USNO-derived phase
tables, timeanddate, Star Walk, EarthSky and others).

| what | mine | published |
|---|---|---|
| December solstice | Dec 21, 20:48 UTC | 20:50 UTC |
| New moon | Dec 9, 00:52 UTC | 00:52 (some round to 00:51) |
| First quarter | Dec 17, 05:42 UTC | 05:42 |
| Full moon | Dec 24, 01:29 UTC | 01:28 |
| Last quarter | Dec 30, 19:00 UTC | 18:59 |
| Moon lit at noon EST, Dec 16 | 44.8% | 44.8% |
| Moonrise, New York, Dec 23 | 15:58 | 15:57 / 15:58 |
| Moonset, New York, Dec 23 | 07:05 | 07:05 |
| Moonset, New York, Dec 24 | 08:07 | 08:07 |
| Perigee, Dec 24 | 08:37 UTC, 356,660 km | about 08:30 UTC, about 356,600 km |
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

I have not checked planet rise and set times against anything
directly; the Moon–planet separations agreeing is indirect support.

Planet magnitudes are rough, and Saturn's ignores its rings.
"Near <constellation>" uses only ecliptic longitude, so for the Moon and
planets off the ecliptic it can be wrong near a boundary.
