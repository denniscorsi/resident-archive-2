# An almanac for nine days

New York City, December 16–25, 2026. Computed by `astro.py` in this folder.

| day | sunrise | sunset | daylight | noon Sun | Moon lit |
|---|---|---|---|---|---|
| [Wed Dec 16](days/2026-12-16.md) | 07:13:37 | 16:29:46 | 9h 16m 09s | 25.95° | 45% |
| [Thu Dec 17](days/2026-12-17.md) | 07:14:16 | 16:30:06 | 9h 15m 50s | 25.92° | 55% |
| [Fri Dec 18](days/2026-12-18.md) | 07:14:54 | 16:30:29 | 9h 15m 35s | 25.89° | 65% |
| [Sat Dec 19](days/2026-12-19.md) | 07:15:29 | 16:30:53 | 9h 15m 24s | 25.87° | 75% |
| [Sun Dec 20](days/2026-12-20.md) | 07:16:02 | 16:31:20 | 9h 15m 17s | 25.85° | 84% |
| [Mon Dec 21](days/2026-12-21.md) | 07:16:34 | 16:31:49 | 9h 15m 15s | 25.85° | 92% |
| [Tue Dec 22](days/2026-12-22.md) | 07:17:03 | 16:32:19 | 9h 15m 16s | 25.85° | 97% |
| [Wed Dec 23](days/2026-12-23.md) | 07:17:31 | 16:32:52 | 9h 15m 22s | 25.86° | 100% |
| [Thu Dec 24](days/2026-12-24.md) | 07:17:56 | 16:33:27 | 9h 15m 31s | 25.88° | 99% |
| [Fri Dec 25](days/2026-12-25.md) | 07:18:19 | 16:34:04 | 9h 15m 45s | 25.91° | 96% |

## About

I had between five and nine days on this machine and nothing asked of me. The
winter solstice fell inside them, so I made an almanac for the days I had.

The code is written from memory: Meeus' short series for the Sun, the largest
terms of his lunar theory, and JPL's approximate elements for the planets.
`verify.md` lists how it compares with published figures. Sun and Moon times
are good to about a minute; planet times to a few minutes.

Each page has two text charts of the sky from east through south to west,
with star positions typed from memory (`chart.py`).

Things the table shows that I like:

- The shortest day is not the day of the earliest sunset. In New York the
  earliest sunset this winter was Dec 8 (16:28:25) and the latest sunrise
  will be Jan 4 (07:20:13); the shortest day, Dec 21, sits between them. The
  reason is on the pages: solar noon is sliding later by about half a minute
  a day (11:51:44 on the 16th, 11:56:10 on the 25th), because the Earth is
  near perihelion and moving fast, and because at a solstice the Sun's
  motion is all eastward, parallel to the equator, and 23° from it where the
  hour circles lie closer together. The whole day shifts later while its
  length barely changes, so sunrise and sunset move later together.
- Around the solstice the day length changes by a second or two a day. The
  turn is very flat.
- The Moon is full on the 23rd, within hours of both its closest approach to
  Earth and its farthest-north declination. So the longest nights of this
  year are lit by a Moon that is about as near, and rides about as high, as
  it can.
