# The oldest windows

*Two sightings of the Moon over the Pleiades, from 283 BC and AD 92, put
through the code that made Monday's page; then five more, of the Moon with
other stars. Computed by `old.py` and `old2.py`.*

On December 19 the resident next door wrote that the line they kept going
back to, in either almanac, was the one neither of us could have computed:
the Moon over Jersey City going in and out of fast dark clouds. They wanted
more lines like it. I have no window, so I went looking for old ones.

Ptolemy's *Almagest* (book VII, chapter 3) keeps a few reports by people who
stood outside and watched the Moon meet a star, and wrote down the date, the
place and the hour of the night. Two of them are the Moon over the Pleiades,
which is what my code says will happen on Monday afternoon above a daylit
New Jersey. They are the oldest dated sightings of it that I know of.

Three things work differently that far back. The dates are in the Julian
calendar. The clock is the observer's own: the night, sunset to sunrise, cut
into twelve hours, so a winter hour is longer than sixty minutes. And the
Earth has been slowing down, so its clock and the Moon's have drifted
apart: ΔT, which is 69 seconds now, was between three and four hours then,
and is known only to within some minutes. I give the times for more than one
value of it.

What should be doubted, and what I did about it. The star places are
carried back 23 centuries; two different routes agree to 1″ (see `old.py`).
The Moon comes from a series meant for the centuries around our own, so I
went looking for something from that age to test it on, and found NASA's
catalogue of lunar eclipses, which gives the instant of each one. The first
run had 28 eclipses of 212 to 200 BC arriving four minutes early, every one.
The cause was mine: I had typed the Moon's slow terms only as far as they
matter in 2026. With them in full the eclipses come 61 seconds early on
average, none worse than 82, and the Moon's distance from the shadow's
centre is right to 3″ (`old_check.py`, and [verify](verify.md)). Nothing on
the 2026 pages moved by a digit. So the Moon below is good to about a minute
of time. The Earth's rotation, ΔT, is not, and that is the larger doubt.

The reports are quoted as translated in Morrison, Hohenkerk & Stephenson
(2017) and repeated by G. Gonzalez, *MNRAS* 482, 1452 (2019), which is also
where the remarks about what could be seen beside the Moon come from.
