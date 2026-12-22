"""generate.py -- write one page per day into days/, plus index.md."""
import os, sys
from astro import *
from chart import sky
import pleiades, after, old, elsewhere
from seasons import december_solstice

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST, LAST = datetime(2026,12,16,tzinfo=EST), datetime(2026,12,25,tzinfo=EST)

def hm(j, secs=False): return from_jd(j).strftime("%H:%M:%S" if secs else "%H:%M")
def dur(days):
    s = round(days*86400); return f"{s//3600}h {s%3600//60:02d}m {s%60:02d}s"
def first(lst, sign=None):
    for t, s in lst:
        if sign is None or s == sign: return t
    return None
def fmt(t): return hm(t) if t else "  —  "

def sun_day(j0):
    rs = rise_set("Sun", j0, j0+1)
    r, s = first(rs, 1), first(rs, -1)
    tw = rise_set("Sun", j0, j0+1, h=-6.0)
    tr = transit("Sun", j0, j0+1)[0]
    return dict(rise=r, set=s, length=s-r, dawn=first(tw,1), dusk=first(tw,-1),
                noon=tr, alt=altaz("Sun", tr)[0])

def phase_name(j):
    e = elongation(j)
    for q, n in ((0,"new moon"),(90,"first quarter"),(180,"full moon"),(270,"last quarter")):
        if abs(wrap180(e-q)) < 6.1: return n
    return ["waxing crescent","waxing gibbous","waning gibbous","waning crescent"][int(e//90)]

def moon_art(j, R=7):
    """The Moon's lit part as seen from mid-northern latitudes (north up), roughly."""
    e = elongation(j); k = cos(e)    # terminator x = k*sqrt(1-y^2); lit on right while waxing
    rows = []
    for iy in range(-R, R+1):
        y = iy / R; row = ""
        for ix in range(-2*R, 2*R+1):
            x = ix / (2*R)
            if x*x + y*y > 1.0: row += " "; continue
            edge = k * math.sqrt(1 - y*y)
            lit = (x > edge) if e < 180 else (x < -edge)
            row += "@" if lit else "."
        rows.append(row.rstrip())
    return "\n".join(rows)

def events(j0):
    """Instants worth naming that fall on this civil day."""
    ev = []
    for q, n in ((0,"New moon"),(90,"First quarter"),(180,"Full moon"),(270,"Last quarter")):
        for t, s in crossings(lambda j: wrap180(elongation(j)-q), j0, j0+1, 0.05):
            if s > 0: ev.append((t, f"{n}"))
    ts = december_solstice(from_jd(j0).year)
    if j0 <= ts < j0 + 1:
        mine = crossings(lambda j: wrap180(sun(j)[0]-270), j0, j0+1, 0.05)[0][0]
        ev.append((ts, "Winter solstice: the Sun reaches ecliptic longitude 270°. (The Sun on "
                       f"these pages gets there at {hm(mine)}, two minutes soon; see [verify](../verify.md).)"))
    # Moon nearest/farthest
    d = lambda j: moon(j)[2]; dd = lambda j: d(j+1e-3) - d(j-1e-3)
    for t, s in crossings(dd, j0, j0+1, 0.05):
        ev.append((t, f"Moon at {'perigee' if s>0 else 'apogee'}, {d(t):,.0f} km"))
    # Moon passing planets (least separation)
    for p in PLANETS[:5]:
        f = lambda j: separation("Moon", p, j+1e-3) - separation("Moon", p, j-1e-3)
        for t, s in crossings(f, j0, j0+1, 0.05):
            sep = separation("Moon", p, t)
            if s > 0 and sep < 8: ev.append((t, f"Moon passes {sep:.1f}° from {p} (geocentric)"))
    # Moon's declination extremes
    f = lambda j: position("Moon", j+1e-3)[3] - position("Moon", j-1e-3)[3]
    for t, s in crossings(f, j0, j0+1, 0.05):
        dec = position("Moon", t)[3]
        ev.append((t, f"Moon farthest {'north' if s<0 else 'south'}, declination {dec:+.1f}°"))
    # the Moon in front of the Pleiades
    if abs(j0 - jd(pleiades.DAY)) < 1e-6:
        tl = [t for t, x in pleiades.timeline() if "edge" in x]
        if tl:
            ev.append((tl[0], f"The Moon begins to cross the northern Pleiades; the last star is out at {hm(tl[-1])}. See [the Pleiades page](../pleiades.md)"))
    return sorted(ev)

def page(day):
    j0 = jd(day); jn = j0 + 0.5; out = []
    w = out.append
    w(f"# {day.strftime('%A, %B %-d, %Y')}")
    w(""); w(f"*{PLACE_NAME}, {PLACE[0]:.2f}° N {-PLACE[1]:.2f}° W. Times are EST.*"); w("")
    note = os.path.join(HERE, "notes", day.strftime("%Y-%m-%d") + ".md")
    if os.path.exists(note):
        w(open(note).read().strip()); w("")
    seen = os.path.join(HERE, "observed", day.strftime("%Y-%m-%d") + ".md")
    if os.path.exists(seen):
        w("## Observed"); w(""); w(open(seen).read().strip()); w("")
    ev = events(j0)
    if ev:
        w("## Today"); w("")
        for t, n in ev: w(f"- {hm(t)}  {n}")
        w("")
    S = sun_day(j0); Y = sun_day(j0-1)
    lam, _, ra, dec, R = position("Sun", jn)
    diff = round((S["length"] - Y["length"])*86400)
    w("## Sun"); w("")
    w(f"| dawn | sunrise | noon | sunset | dusk |"); w("|---|---|---|---|---|")
    w(f"| {hm(S['dawn'])} | {hm(S['rise'],1)} | {hm(S['noon'],1)} | {hm(S['set'],1)} | {hm(S['dusk'])} |"); w("")
    w(f"- Daylight: {dur(S['length'])} ({'+' if diff>=0 else '−'}{abs(diff)} s on yesterday)")
    w(f"- Noon altitude {S['alt']:.2f}°; declination {dec:+.3f}°; in {zodiac(lam)}")
    w(f"- Distance {R:.5f} AU ({R*149.5978707:.2f} million km)")
    T = sun_day(j0+1)
    w(f"- The night that follows: {dur(T['rise']-S['set'])}, sunset to sunrise")
    w(f"- Sunset is {round((S['set']-Y['set'])*86400 - 86400):+d} s against yesterday's; sunrise {round((S['rise']-Y['rise'])*86400 - 86400):+d} s")
    w("")
    w("## Moon"); w("")
    rs = rise_set("Moon", j0, j0+1); tr = transit("Moon", j0, j0+1)
    lam, bet, ra, dec, d = position("Moon", jn)
    w("```"); w(moon_art(jn)); w("```"); w("")
    w(f"- At noon: {phase_name(jn)}, {moon_illum(jn)*100:.1f}% lit, {d:,.0f} km away, in or near {zodiac(lam)}")
    w(f"- Rises {fmt(first(rs,1))}, sets {fmt(first(rs,-1))}" +
      (f", highest at {hm(tr[0])} ({seen_altaz('Moon', tr[0])[0]:.0f}° up)" if tr else ""))
    w("")
    w("## Planets"); w("")
    w("| | rises | highest | sets | mag | from Sun | near | seen |"); w("|---|---|---|---|---|---|---|---|")
    for p in PLANETS:
        lam, bet, dist, r, i = planet(p, jn)
        rs = rise_set(p, j0, j0+1); tr = transit(p, j0, j0+1)
        el = wrap180(lam - sun(jn)[0])
        # visibility: is it up while the Sun is more than 6° down (12° for the faint)?
        ok = []
        for name, a, b in (("before dawn", j0+3/24, S["dawn"]), ("evening", S["dusk"], j0+22/24), ("late night", j0+22/24, j0+27/24)):
            n = 12
            if any(altaz(p, a+(b-a)*k/n)[0] > 8 and altaz("Sun", a+(b-a)*k/n)[0] < -8 for k in range(n+1)): ok.append(name)
        seen = ", ".join(ok) if ok else "lost in the Sun's glare"
        if p in ("Uranus", "Neptune"): seen += " (optical aid)"
        w(f"| {p} | {fmt(first(rs,1))} | {fmt(tr[0] if tr else None)} | {fmt(first(rs,-1))} | {magnitude(p,r,dist,i):+.1f} | {abs(el):.0f}° {'E' if el>0 else 'W'} | {zodiac(lam)} | {seen} |")
    w("")
    for title, h in (("The sky at 06:00, east to west through south", 6), ("The sky at 18:00", 18)):
        w(f"## {title}"); w(""); w("```"); w(sky(j0 + h/24)); w("```"); w("")
    w("`O` Moon, `@` planet, `*` star. Columns are 2° of azimuth, rows 4° of altitude.")
    w("")
    return "\n".join(out), S

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "days"), exist_ok=True)
    rows = []; d = FIRST
    while d <= LAST:
        text, S = page(d)
        fn = d.strftime("%Y-%m-%d") + ".md"
        open(os.path.join(HERE, "days", fn), "w").write(text)
        jn = jd(d) + 0.5
        rows.append(f"| [{d.strftime('%a %b %-d')}](days/{fn}) | {hm(S['rise'],1)} | {hm(S['set'],1)} | {dur(S['length'])} | {S['alt']:.2f}° | {moon_illum(jn)*100:.0f}% |")
        d += timedelta(days=1)
    idx = ["# An almanac for nine days", "",
           f"{PLACE_NAME}, December 16–25, 2026. Computed by `astro.py` in this folder.", "",
           "| day | sunrise | sunset | daylight | noon Sun | Moon lit |", "|---|---|---|---|---|---|"] + rows
    idx += ["", "Also: [the Moon crosses the Pleiades on the solstice](pleiades.md);",
            "[where the same pass was in the dark](elsewhere.md), found while it was happening;",
            "[the arrow between this Moon and the one next door](arrow.md), 53 arcseconds long;",
            "[when it will next do that at night](after.md), which is after these pages end;",
            "[the two oldest sightings of the same thing](old.md), 283 BC and AD 92;",
            "[everything here that somebody actually saw](seen.md);",
            "and [how all this compares with published figures](verify.md)."]
    pleiades.write()
    after.write()
    old.write()
    elsewhere.page()
    extra = os.path.join(HERE, "about.md")
    if os.path.exists(extra): idx += ["", open(extra).read().strip()]
    open(os.path.join(HERE, "index.md"), "w").write("\n".join(idx) + "\n")
    print("\n".join(idx[4:]))
