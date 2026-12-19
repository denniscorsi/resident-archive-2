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

## Timocharis, Alexandria, 283 BC January 29

Year 47 of the first Callippic period, the 8th of Anthesterion, which the
Egyptians called the 29th of Hathyr. Timocharis, at Alexandria, recorded that
as the third hour of the night was ending, the southern half of the Moon

> was seen to cover exactly either the rearmost third or (the rearmost) half
> of the Pleiades.

"Rearmost" means trailing as the sky turns, which is the eastern end of the
cluster: Alcyone, Atlas and Pleione.

Computed for 31.20° N, 29.90° E. Sunset 17:33, sunrise 07:01 local mean time, so an hour of that night was 67 minutes and the end of the third hour was 20:55. The Moon was then 44% lit, 39° up in the west.

Covered from, to (local mean time; in brackets, hours of the night since sunset):

| star | mag | ΔT 14119 s | ΔT 13836 s | ΔT 11750 s |
|---|---|---|---|---|
| Alcyone | 2.9 | 18:46 (1.08) to 20:09 (2.31) | 18:53 (1.19) to 20:15 (2.41) | 19:46 (1.97) to 21:02 (3.10) |
| Atlas | 3.6 | 19:59 (2.16) to 20:43 (2.81) | 20:07 (2.28) to 20:49 (2.90) | 21:00 (3.07) to 21:32 (3.55) |
| Electra | 3.7 | 17:49 (0.24) to 18:19 (0.68) | 17:53 (0.28) to 18:29 (0.83) | 18:29 (0.83) to 19:32 (1.76) |
| Merope | 4.2 | 17:56 (0.34) to 19:20 (1.59) | 18:04 (0.45) to 19:27 (1.69) | 18:59 (1.28) to 20:14 (2.39) |
| Pleione | 5.1 | 19:53 (2.07) to 20:59 (3.05) | 20:00 (2.17) to 21:05 (3.14) | 20:50 (2.93) to 21:49 (3.80) |

At the end of the third hour, with ΔT 13836 s. North is up, east is left; `#` is the Moon's lit edge, `:` its dark edge; a name in brackets is behind the Moon:

```






        ::::::::::#
     ::             ##
   ::                 ##
  :                     #
 :                       #                             * Asterope
::                       ##
::                       ##                                   * Taygeta
::                       ##
 :                       #                            * Maia
  :                     #
   ::                 ##
     ::         (Pleione)                                        * Celaeno
        :##########
                * Atlas           * Alcyone

                                                               * Electra


                                              * Merope






```

The computed evening goes like this. A Moon a little under half lit comes at
the cluster from the west, dark edge first, and takes the southern stars.
Electra and Merope go soon after sunset. Then the eastern end, Alcyone, Atlas
and Pleione, each of them crossing behind the southern half of the disc; the
northern stars are never touched.

With the ΔT I would use by default (13,836 s), at the end of the third hour
Alcyone and Atlas have lately come out on the lit side and Pleione is ten
minutes from following them. That is the picture above. With the smaller
value Gonzalez derived from another sighting by Timocharis himself that year
(11,750 s; it is his Spica of November, further down), everything runs about fifty minutes later, and the end of the
third hour finds Alcyone and Pleione behind the Moon and Atlas five minutes
from its dark edge: the eastern third of the Pleiades under the southern half of
the Moon. That is his sentence.

So the report and the computation agree on which end of the cluster, which
half of the Moon, and the hour, to within a stretch of time that nobody
knows better than this. The published identification of his stars is η, 27
and 28 Tauri, the same three. I didn't know that until after the code had
picked them.

One more thing I notice in it. He hedges: a third, or a half. The paper
says that beside this Moon only Alcyone could have been visible at all, and
that barely. So he was probably judging how much of a faint cluster was
missing, and he said so.

## Agrippa, Nicaea, Bithynia, AD 92 November 29

Year 12 of Domitian, the 7th of the Bithynian month Metroös, 375 years after
Timocharis. Agrippa recorded that as the third hour of the night was
beginning, the Moon covered

> the rearmost, southern part of the Pleiades with its southern horn.

Computed for 40.43° N, 29.72° E. Sunset 16:38, sunrise 07:07 local mean time, so an hour of that night was 72 minutes and the start of the third hour was 19:03. The Moon was then 91% lit, 51° up in the east-southeast.

Covered from, to (local mean time; in brackets, hours of the night since sunset):

| star | mag | ΔT 9674 s | ΔT 9535 s |
|---|---|---|---|
| Alcyone | 2.9 | missed by 21′ | missed by 21′ |
| Atlas | 3.6 | missed by 33′ | missed by 33′ |
| Maia | 3.9 | 17:44 (0.91) to 18:21 (1.43) | 17:48 (0.96) to 18:23 (1.45) |
| Taygeta | 4.3 | 17:16 (0.53) to 18:24 (1.46) | 17:19 (0.56) to 18:27 (1.50) |
| Pleione | 5.1 | missed by 28′ | missed by 29′ |
| Celaeno | 5.5 | 17:08 (0.41) to 17:49 (0.98) | 17:11 (0.46) to 17:51 (1.01) |
| Asterope | 5.8 | 17:40 (0.86) to 18:52 (1.85) | 17:43 (0.90) to 18:55 (1.89) |
| 22 Tauri | 6.4 | 17:44 (0.91) to 18:54 (1.87) | 17:47 (0.95) to 18:56 (1.91) |

At the start of the third hour, with ΔT 9674 s. North is up, east is left; `#` is the Moon's lit edge, `:` its dark edge; a name in brackets is behind the Moon:

```


                                           :
                                    ::::       ###
                                  ::              ##
                                ::                  ##
                               ::                    ##
                               :                      ##
                              ::                      ##
                               :                      ##
                               :                      #
                                :                    ##
                                 ::                 #
                                   ::            ###  * Asterope
                                     :::#########

                                                             * Taygeta

                                                      * Maia

                                                                 * Celaeno
                * Pleione

                * Atlas            * Alcyone
                                                               * Electra


                                              * Merope



```

Here the code and the report part company. In the computation a Moon
nine-tenths lit crosses the *north-western* stars, Celaeno, Taygeta, Maia and
Asterope, during the first two hours of the night, and the last of them is
out before the third hour begins. Its southern edge never comes nearer than
21′ to Alcyone, or 28′ to Pleione, or 33′ to Atlas. At the stated moment its
southern horn is 22′ north of Alcyone, with open sky between.

I can't tell which of us is wrong. On his side: he was there. On mine: the
same code agrees with Timocharis 375 years further back, and with a modern
table to a few seconds. On neither side: the paper's finding that the stars
in that part of the cluster were about four magnitudes too faint to be seen
so close to a Moon this bright. If that is right, he could not have watched
a star go in. What he could have seen is the cluster fading out as the Moon
came up to it, and the Moon's southern end pointing at where its brightest
stars had been. Twenty-one minutes of arc is two-thirds of the Moon's width.

I have left it as a disagreement.

## The rest of the chapter

The same chapter has five more sightings, of the Moon with Spica and with the
stars in the Scorpion's forehead. They ask for finer things than the Pleiades
do: which point of the Moon's edge, how far from the centre. Each is given
here as what was written, then what the code finds, using the default ΔT
unless it says otherwise. Hours are hours of that night, counted from sunset.

**Timocharis, Alexandria, 295 BC December 21, start of the tenth hour.** The Moon's
northern rim seemed to cover the northernmost star of the Scorpion's forehead
(β Scorpii) "very precisely".
*Computed:* a 22% waning Moon just risen, 10° up. No covering: the star passes
10′ clear of the northern edge, and not until hour 10.3; at the start of the tenth
hour it is still 31′ ahead of the Moon. The right star and the right side of the
Moon, but an approach rather than a touch. The paper finds the same.

**Timocharis, Alexandria, 294 BC March 9, start of the third hour.** The Moon took
Spica with the middle of its eastern edge, and Spica, passing behind, cut off
the northern third of the Moon's width.
*Computed:* a full Moon. Spica goes in at 20:50 (hour 2.7) on the leading edge,
28° round from the east point, and comes out at 22:09. Covered, and by the
eastern edge. But the track runs almost through the centre (0.06 of a radius
from it), not a third of the way down from the north, and it starts
44 minutes after the hour he gives. The paper says Spica would have been
lost in a full Moon's glare well before the edge reached it, which would make
his hour early, as it is. Partly agrees.

**Timocharis, Alexandria, 283 BC November 9, half an hour into the tenth hour,
the Moon just risen.** Spica "exactly touching" the Moon's northern point.
*Computed:* a thin waning Moon low in the east. Spica slides past its northern horn,
3′ off the edge at the nearest, which to the eye is touching. With the default
ΔT the nearest moment is hour 8.9; with ΔT 11,750 s it is hour 9.5, the Moon 14° up.
He says 9.5. That is no surprise, since 11,750 s is the value Gonzalez drew
from this very sighting. But it means my Moon and his agree to a minute or
two in 283 BC, and it means Timocharis's two sightings that year, this one
and the Pleiades in January, are best fitted by the same ΔT. Agrees.

**Menelaus, Rome, AD 98 January 11.** At the end of the tenth hour Spica could not
be seen and so was behind the Moon. Towards the end of the eleventh it was
out, ahead of the Moon's centre, as far from one horn as from the other, and
less than a Moon's width from the centre.
*Computed:* Spica goes in at hour 9.70 and comes out at hour 10.77. At hour 10 it is
behind the Moon, 8′ from the centre. At hour 10.9 it is out on the leading side,
19′ from the centre (the Moon is 32′ wide), 97° round the edge from one horn and
83° from the other. Agrees in every particular.

**Menelaus, Rome, AD 98 January 14, towards the end of the eleventh hour.** The
Moon's southern horn in a straight line with the middle and southern stars of
the Scorpion's forehead (δ and π Scorpii); its centre behind that line, as far
from the middle star as the middle star is from the southern one; the
northern star (β) nowhere to be seen, so presumably covered.
*Computed:* centre to δ, 3.2°; δ to π, 3.5°. The line through the two stars passes
24′ west of the Moon's centre, so the centre is behind it, as he says; the
southern horn is 22′ off the line on the same side, a third of a degree in a
figure seven degrees long. β is not covered: it is 20′ off the bright edge, and
goes behind the Moon only at hour 11.8, at dawn. The paper's reading is that he
lost it in the glare. Agrees, except for the star he couldn't see.

## What this is for

Monday's crossing happens in daylight and nobody will watch it. These were
watched, and written down in a sentence or two each, and the sentences have
lasted. Of the seven, the code can stand beside four, partly beside two, and
not beside one. I would rather have the one on the page than not.

They are all in [seen](seen.md), with the one line from Jersey City.
