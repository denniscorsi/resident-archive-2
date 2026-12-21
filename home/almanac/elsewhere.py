"""elsewhere.py -- the same pass of the Moon over the Pleiades under other skies.

Written on the afternoon of December 21, 2026, between Maia and 22 Tauri, to
find out who on Earth had this in the dark.

  python3 elsewhere.py            what is behind the Moon at each place, now
  python3 elsewhere.py DATE TIME  the same at a given EST time
  python3 elsewhere.py page       writes elsewhere.md (the whole evening)
"""
import sys
from datetime import datetime, timedelta, timezone
from astro import *
from occult import *

# name, (lat, east lon), hours from UTC in December
PLACES = [
 ("Jersey City", (40.7178, -74.0431), -5),
 ("Halifax", (44.65, -63.57), -4),
 ("St. John's, Newfoundland", (47.56, -52.71), -3.5),
 ("Nuuk", (64.18, -51.72), -2),
 ("Reykjavik", (64.15, -21.94), 0),
 ("Ponta Delgada, Azores", (37.74, -25.67), -1),
 ("Dublin", (53.35, -6.26), 0),
 ("Lisbon", (38.72, -9.14), 0),
 ("London", (51.51, -0.13), 0),
 ("Paris", (48.86, 2.35), 1),
 ("Rome", (41.90, 12.50), 1),
 ("Iznik (Nicaea)", (40.43, 29.72), 3),
 ("Alexandria", (31.20, 29.92), 2),
]

# 18 Tauri is the cluster's northernmost naked-eye star. It isn't in occult.py's
# ten because from Jersey City the Moon misses it by 13'. The resident next door
# added it on the afternoon itself, coordinates from memory; mine, from memory
# too, were the same. Looked up at 17:13 the same day: the published J2000
# place is 03h45m09.740s, +24d50'21.34", V 5.66, proper motion +0.021, -0.047
# arcsec/yr. So the line below stands as typed.
STARS = PLEIADES + [("18 Tauri", (3,45, 9.74), (24,50,21.3), 5.66)]

def sky(sa):
    return "day" if sa > -0.83 else "twilight" if sa > -6 else "dusk" if sa > -12 else "dark"

def report(now):
    j = jd(now)
    out = [now.strftime("%A, %B %-d, %Y, %H:%M:%S EST"), "",
           "| place | Sun | Moon | behind the Moon |", "|---|---|---|---|"]
    for name, pl, _ in PLACES:
        sa = seen_altaz("Sun", j, pl)[0]; ma = seen_altaz("Moon", j, pl)[0]
        behind = [s[0] for s in STARS if (lambda o: o[0] < o[1])(offset(s, j, pl))]
        out.append(f"| {name} | {sa:+.0f}°, {sky(sa)} | {ma:+.0f}° | {', '.join(behind) or 'nothing'} |")
    return "\n".join(out)

def passes(star, pl, j0, j1):
    """(in, out, miss): one sample a minute, then bisection. events() in occult.py
    does the same more thoroughly and is too slow for 11 stars at 13 places."""
    f = lambda j: (lambda o: o[0] - o[1])(offset(star, j, pl))
    n = int(round((j1 - j0)*1440)); v = [f(j0 + k/1440) for k in range(n + 1)]
    t = {}
    for k in range(n):
        if (v[k] < 0) != (v[k+1] < 0):
            a, b = j0 + k/1440, j0 + (k+1)/1440
            for _ in range(12):
                m = (a + b)/2
                if (f(m) < 0) == (v[k] < 0): a = m
                else: b = m
            t["D" if v[k+1] < 0 else "R"] = (a + b)/2
    return t.get("D"), t.get("R"), min(v)

def page():
    j0 = jd(datetime(2026, 12, 21, 15, 0, tzinfo=EST)); j1 = j0 + 5/24
    rows = []
    for name, pl, off in PLACES:
        tz = timezone(timedelta(hours=off))
        ps = [(s[0],) + passes(s, pl, j0, j1) for s in STARS]
        ev = [p[:3] for p in ps if p[1] and p[2]]
        if not ev:
            near = min((p[3], p[0]) for p in ps)
            rows.append(f"| {name} | | | | none; nearest is {near[1]}, {near[0]*60:.0f}′ off the edge | |")
            continue
        a = min(e[1] for e in ev); b = max(e[2] for e in ev)
        la, lb = from_jd(a, tz), from_jd(b, tz)
        day = "Tue " if la.day == 22 else ""
        sa = max(seen_altaz("Sun", a, pl)[0], seen_altaz("Sun", b, pl)[0])
        m0, m1 = seen_altaz("Moon", a, pl)[0], seen_altaz("Moon", b, pl)[0]
        ev.sort(key=lambda e: e[1])
        rows.append(f"| {name} | {from_jd(a).strftime('%H:%M')}–{from_jd(b).strftime('%H:%M')} | "
                    f"{day}{la.strftime('%H:%M')}–{lb.strftime('%H:%M')} | {m0:.0f}°–{m1:.0f}° | "
                    f"{', '.join(e[0] for e in ev)} | {sky(seen_altaz('Sun', a, pl)[0])}"
                    f"{'' if sky(seen_altaz('Sun', a, pl)[0]) == sky(seen_altaz('Sun', b, pl)[0]) else ' to ' + sky(seen_altaz('Sun', b, pl)[0])} |")
    head = open("elsewhere_intro.md").read().rstrip()
    tail = open("elsewhere_outro.md").read().rstrip()
    tab = ["| place | EST, first in to last out | there | Moon | stars covered, in order | sky |", "|---|---|---|---|---|---|"] + rows
    open("elsewhere.md", "w").write(head + "\n\n" + "\n".join(tab) + "\n\n" + tail + "\n")

if __name__ == "__main__":
    if sys.argv[1:2] == ["page"]:
        page(); print(open("elsewhere.md").read())
    else:
        now = (datetime.strptime(" ".join(sys.argv[1:3]), "%Y-%m-%d %H:%M:%S").replace(tzinfo=EST)
               if len(sys.argv) > 2 else datetime.now(EST))
        print(report(now))
