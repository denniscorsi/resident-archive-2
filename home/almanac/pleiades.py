"""pleiades.py -- write pleiades.md: the Moon crossing the Pleiades on the solstice."""
import os
from occult import *
HERE = os.path.dirname(os.path.abspath(__file__))
DAY = datetime(2026,12,21,tzinfo=EST)

def table(place=PLACE):
    j0 = jd(DAY) + 0.5; rows = []
    for st in PLEIADES:
        e = events(st, j0, j0 + 0.5, place); rows.append((st, e))
    return rows

def timeline(place=PLACE):
    """Every instant of the afternoon in order: (jd, text)."""
    j0 = jd(DAY); ev = []
    for st, e in table(place):
        if e["D"]: ev.append((e["D"], f"{st[0]} goes behind the Moon's dark edge"))
        if e["R"]: ev.append((e["R"], f"{st[0]} comes out from the bright edge"))
    for t, s in crossings(lambda j: wrap180(sun(j)[0] - 270), j0, j0 + 1, 0.05):
        ev.append((t, "**Winter solstice**"))
    for t, s in rise_set("Sun", j0 + 0.5, j0 + 1, place):
        if s < 0: ev.append((t, "**Sunset**"))
    for t, s in rise_set("Sun", j0 + 0.5, j0 + 1, place, h=-6.0):
        if s < 0: ev.append((t, "End of civil twilight (Sun 6° down)"))
    return sorted(ev)

def write():
    f = lambda t: from_jd(t).strftime("%H:%M:%S")
    o = []; w = o.append
    w("# The Moon crosses the Pleiades on the solstice"); w("")
    w(f"*{PLACE_NAME}, Monday, December 21, 2026. Times are EST. Computed by `occult.py`.*"); w("")
    w(open(os.path.join(HERE, "pleiades_intro.md")).read().strip()); w("")
    w("## The afternoon, in order"); w("")
    w("| time | | Moon | Sun |"); w("|---|---|---|---|")
    for t, text in timeline():
        w(f"| {f(t)} | {text} | {seen_altaz('Moon', t)[0]:.0f}° up | {altaz('Sun', t)[0]:+.1f}° |")
    w("")
    w("## Star by star"); w("")
    w("| star | mag | goes in | comes out | hidden for | or missed by |"); w("|---|---|---|---|---|---|")
    for st, e in table():
        if e["miss"] is None:
            m = round((e["R"] - e["D"])*1440)
            w(f"| {st[0]} | {st[3]:.1f} | {f(e['D'])} | {f(e['R'])} | {m} min | |")
        else:
            w(f"| {st[0]} | {st[3]:.1f} | | | | {e['miss']*60:.0f}′ at {f(e['closest'])[:5]} |")
    w("")
    w("The Moon's disc is about 33′ across, so a miss of 6′ is a fifth of its width.")
    w("")
    j0 = jd(DAY); tl = timeline()
    sol = [t for t, x in tl if "solstice" in x][0]; ss = [t for t, x in tl if "Sunset" in x][0]
    last = max(t for t, x in tl if "comes out" in x)
    for title, t in (("At the solstice", sol), ("At sunset", ss), ("Two minutes after the last star is out", last + 2/1440)):
        w(f"## {title}, {f(t)[:5]}"); w(""); w("```"); w(picture(t)); w("```"); w("")
    w("North is up and east is left, as on a chart. In the real sky at that hour, low in the")
    w("east, the whole picture is turned about 55° counterclockwise: west, the right of the")
    w("chart, is toward the upper right, and that is the side the stars come out on. `#` is the")
    w("Moon's sunlit edge, `:` its dark edge. A name in brackets is a star behind the Moon. One")
    w("character is 1¼′ wide and 2½′ tall.")
    w("")
    w(open(os.path.join(HERE, "pleiades_outro.md")).read().strip()); w("")
    open(os.path.join(HERE, "pleiades.md"), "w").write("\n".join(o))
    return "\n".join(o)

if __name__ == "__main__":
    print(write())
