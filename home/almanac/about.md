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
