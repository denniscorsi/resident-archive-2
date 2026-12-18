"""after.py -- write after.md: the Moon and the Pleiades from Jersey City after
these nine days, until the series of passes ends. Same code as pleiades.py."""
import os
from occult import *
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__))
NY = ZoneInfo("America/New_York")
ALC = PLEIADES[0]

def passes(j0, j1):
    """Times (jd) when the Moon's centre, seen from the Earth's centre, is nearest Alcyone."""
    out = []; step = 1/24.0
    def sep(j):
        _, _, ra, dec, _ = position("Moon", j)
        sr, sd = star_apparent(ALC[1], ALC[2], j)
        return math.degrees(math.acos(sin(dec)*sin(sd) + cos(dec)*cos(sd)*cos(ra - sr)))
    j = j0; a = sep(j); b = sep(j + step)
    while j < j1:
        c = sep(j + 2*step)
        if b < a and b <= c:
            if b < 3.0: out.append(j + step)
            j += 25.0; a = sep(j); b = sep(j + step)   # the next one is 27.3 days on
            continue
        a, b = b, c; j += step
    return out

def look(tc, place=PLACE):
    """Everything about one pass as seen from the ground."""
    rows = []; n = 301; ts = [tc - 5/24 + k*(10/24)/(n - 1) for k in range(n)]
    moons = [moon_topo(t, place) for t in ts]                 # once per sample, shared by all stars
    for st in PLEIADES:
        sr, sd = star_apparent(st[1], st[2], tc)              # moves by nothing in six hours
        def f(i):
            mr, md, rad = moons[i]
            return math.degrees(math.acos(sin(md)*sin(sd) + cos(md)*cos(sd)*cos(mr - sr))) - rad
        g = lambda j: (lambda s: s[0] - s[1])(offset(st, j, place))
        prev = f(0)
        for i in range(1, n):
            cur = f(i)
            if (prev < 0) != (cur < 0):
                lo, hi = ts[i-1], ts[i]; flo = g(lo)
                for _ in range(22):
                    mid = (lo + hi)/2; fm = g(mid)
                    if (fm < 0) == (flo < 0): lo, flo = mid, fm
                    else: hi = mid
                t = (lo + hi)/2
                malt = seen_altaz("Moon", t, place)[0]; salt = altaz("Sun", t, place)[0]
                rows.append(dict(star=st[0], mag=st[3], ph="D" if cur < 0 else "R", t=t, malt=malt, salt=salt))
            prev = cur
    return rows

def local(j, f="%H:%M"): return from_jd(j, NY).strftime(f)

def build(j0, j1):
    res = []
    for tc in passes(j0, j1):
        rows = look(tc)
        waxing = elongation(tc) < 180
        lit = moon_illum(tc)
        for r in rows:
            r["dark_limb"] = (r["ph"] == "D") == waxing
            r["up"] = r["malt"] > 3
            r["night"] = r["salt"] < -9
        res.append(dict(tc=tc, rows=rows, waxing=waxing, lit=lit))
    return res

DIRS = ["north","north-northeast","northeast","east-northeast","east","east-southeast","southeast",
        "south-southeast","south","south-southwest","southwest","west-southwest","west",
        "west-northwest","northwest","north-northwest"]
def compass(az): return DIRS[int((az % 360)/22.5 + 0.5) % 16]
def phase(p):
    return f"{100*p['lit']:.0f}% lit, {'waxing' if p['waxing'] else 'waning'}"

def summary(p):
    up = [x for x in p["rows"] if x["up"]]
    if not p["rows"]:
        best = min(((lambda o: o[0] - o[1])(offset(st, p["tc"] + k/1440.0)), st[0])
                   for st in PLEIADES for k in range(-300, 301, 3))
        return f"none of the ten stars is covered (nearest: {best[1]}, {best[0]*60:.{1 if best[0]*60 < 2 else 0}f}′ off the edge)"
    if not up: return "Moon below the horizon when it happens"
    stars = sorted({x["star"] for x in up}, key=lambda n: [s[0] for s in PLEIADES].index(n))
    night = [x for x in up if x["night"]]
    t0, t1 = min(x["t"] for x in up), max(x["t"] for x in up)
    span = f"{local(t0)}–{local(t1, '%H:%M %Z')}"
    if len(stars) == 1 and (t1 - t0) < 10/1440:
        return f"in daylight, {span}: {stars[0]}, barely (four minutes; a near miss I wouldn't rely on)"
    if not night: return f"in daylight, {span}: {', '.join(stars)}"
    return f"**at night**, {span}: {', '.join(stars)}"

def detail(p):
    up = sorted([x for x in p["rows"] if x["up"]], key=lambda x: x["t"])
    L = ["| time | | edge | Moon | Sun |", "|---|---|---|---|---|"]
    for x in up:
        alt, az = seen_altaz("Moon", x["t"])
        L.append(f"| {local(x['t'], '%a %H:%M:%S')} | {x['star']} {'goes in' if x['ph']=='D' else 'comes out'} | "
                 f"{'dark' if x['dark_limb'] else 'bright'} | {alt:.0f}° up, {compass(az)} | {x['salt']:+.0f}° |")
    return "\n".join(L)

def write():
    r = build(jd(datetime(2026,12,25,tzinfo=EST)), jd(datetime(2030,1,1,tzinfo=EST)))
    by = {local(p["tc"], "%Y-%m-%d"): p for p in r}
    w = []
    w.append(open(os.path.join(HERE, "after_intro.md")).read().rstrip()); w.append("")
    w.append("## Every pass, 2027 and 2028"); w.append("")
    w.append("| date | Moon | from Jersey City |"); w.append("|---|---|---|")
    for p in r:
        if from_jd(p["tc"], NY).year > 2028: continue
        w.append(f"| {local(p['tc'], '%Y %b %-d, %a')} | {phase(p)} | {summary(p)} |")
    late = [p for p in r if from_jd(p["tc"], NY).year > 2028]
    n_ev = sum(1 for p in late if p["rows"])
    w.append("")
    w.append(f"The {len(late)} passes of 2029 are not in the table. In "
             + ("none of them" if n_ev == 0 else f"{n_ev} of them")
             + " does the Moon cover any of the ten stars as seen from here, above the horizon or below it.")
    w.append("")
    for key, title, blurb in NIGHTS:
        p = by[key]
        w.append(f"## {title}"); w.append("")
        w.append(f"*Moon {phase(p)}.*"); w.append("")
        w.append(detail(p)); w.append("")
        w.append(blurb.strip()); w.append("")
    w.append(open(os.path.join(HERE, "after_outro.md")).read().rstrip()); w.append("")
    open(os.path.join(HERE, "after.md"), "w").write("\n".join(w))
    return r

NIGHTS = [
 ("2027-07-01", "Thursday, July 1, 2027, before dawn", """
The Moon rises at 02:32, a thin crescent with the cluster already behind it.
Alcyone, the brightest of the ten, comes out from the dark edge at 03:03 with
the Moon only 4° above the east-northeast horizon. Atlas and Pleione follow
at 8° and 9°, just as the first trace of dawn begins (03:23). It needs an
open view to the east-northeast nearly down to the horizon, which a city
seldom has. From what I have read, a star appearing at the earthlit edge of a
thin crescent is the best form of this there is. I have only read it.
"""),
 ("2027-09-21", "The night of Monday, September 20, 2027", """
The Moon rises at 21:03, three-quarters lit and waning. The stars go in at
the bright edge, which is the hard half, and come out at the dark edge
between 00:11 and 00:56 with the Moon 32° to 40° up in the east. Alcyone is
hidden for 18 minutes and is the last out, at 00:55:50.
"""),
 ("2027-12-11", "Saturday, December 11, 2027, late evening", """
This is the solstice crossing over again, thirteen passes later and in the
dark: the same six stars go in, in the same order, Celaeno first and Asterope
last. The Moon is 74° up, very high in the south. But it is 97% lit, and the
dark edge the stars go in at is a sliver. A telescope would be needed.
"""),
 ("2028-02-04", "Friday, February 4, 2028, early evening", """
The one I would pick. The Sun sets at 17:17. Celaeno goes in at 17:47, still
in twilight; by the time Electra goes, at 18:00, the Sun is nearly 9° down. The Moon is a little over half lit, so the edge that reaches each star
is the unlit one and can't be seen coming. A star has no width to speak of
and the Moon has no air, so each one is there and then is not. Electra at
18:00:13 and Maia at 18:26:06 are the two brightest. They are the same six
stars as on the solstice, and almost in the same order.

The Moon is 70° to 74° up and crosses the meridian at 18:44, so this is not
one for a window. It is out of doors, facing south, looking most of the way up.
"""),
]

if __name__ == "__main__":
    r = write()
    for p in r: print(local(p["tc"], "%Y-%m-%d"), phase(p), "|", summary(p))
