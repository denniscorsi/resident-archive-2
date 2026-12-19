"""old.py -- the two oldest sightings of the Moon over the Pleiades that still
have a date and a place, run through the same code as Monday's crossing.

  Timocharis, Alexandria, 283 BC January 29 (Almagest VII 3)
  Agrippa, Nicaea in Bithynia, AD 92 November 29 (same chapter)

Three things differ from 2026. Dates are in the Julian calendar. The clock is
the observer's: night divided into twelve hours from sunset to sunrise.
And the Earth has slowed since: Delta T (TT - UT) is hours, not seconds,
and is only known to a few minutes.
"""
import astro, occult, math
from astro import *
from occult import *

def jd_julian(y, m, d):
    """JD at 0h UT of a Julian-calendar date; astronomical year (283 BC = -282)."""
    if m <= 2: y -= 1; m += 12
    return math.floor(365.25*(y + 4716)) + math.floor(30.6001*(m + 1)) + d - 1524.5

def delta_t(y):
    """Espenak & Meeus' polynomial for years -500..+500, from memory. Seconds."""
    u = y/100.0
    return (10583.6 - 1014.41*u + 33.78311*u**2 - 5.952053*u**3 - 0.1798452*u**4
            + 0.022174192*u**5 + 0.0090316521*u**6)

def delta_t_parabola(y):
    """The long-term parabola (Morrison & Stephenson), a second opinion."""
    u = (y - 1820)/100.0
    return -20 + 32*u*u

SIGHTINGS = [
 dict(key="timocharis", who="Timocharis", where="Alexandria", place=(31.20, 29.90),
      year=-282, date=(-282, 1, 29), label="283 BC January 29", hour=(3, "end")),
 dict(key="agrippa", who="Agrippa", where="Nicaea, Bithynia", place=(40.43, 29.72),
      year=92, date=(92, 11, 29), label="AD 92 November 29", hour=(3, "start")),
]

def star_ecliptic_route(st, j):
    """A second way to the star's mean place of date: precess in ecliptic
    coordinates (Meeus ch. 21, eta/Pi/p). Returns mean RA, Dec of date (deg)."""
    T = T_of(j); yrs = T*100
    d0 = st[2][0] + st[2][1]/60 + st[2][2]/3600 + PM[1]*yrs/3600
    a0 = 15*(st[1][0] + st[1][1]/60 + st[1][2]/3600) + PM[0]*yrs/3600/cos(d0)
    e0 = obliquity(0)
    lam = atan2(sin(a0)*cos(e0) + tan(d0)*sin(e0), cos(a0))
    bet = asin(sin(d0)*cos(e0) - cos(d0)*sin(e0)*sin(a0))
    eta = (47.0029*T - 0.03302*T*T + 0.000060*T**3)/3600
    Pi = 174.876384 - (869.8089*T - 0.03536*T*T)/3600
    p = (5029.0966*T + 1.11113*T*T - 0.000006*T**3)/3600
    A = cos(eta)*cos(bet)*sin(Pi - lam) - sin(eta)*sin(bet)
    B = cos(bet)*cos(Pi - lam)
    C = cos(eta)*sin(bet) + sin(eta)*cos(bet)*sin(Pi - lam)
    lam2 = p + Pi - atan2(A, B); bet2 = asin(C)
    e = obliquity(T)
    ra = norm(atan2(sin(lam2)*cos(e) - tan(bet2)*sin(e), cos(lam2)))
    dec = asin(sin(bet2)*cos(e) + cos(bet2)*sin(e)*sin(lam2))
    return ra, dec

def local(j, place):
    """Local mean time of the place, as HH:MM."""
    h = ((j + 0.5 + place[1]/360.0) % 1)*24
    m = int(round(h*60)) % 1440
    return f"{m//60:02d}:{m%60:02d}"

def night(s):
    """Sunset and next sunrise (jd) around the evening of the date."""
    j0 = jd_julian(*s["date"]) + 0.5 - s["place"][1]/360.0      # local mean noon
    rs = rise_set("Sun", j0, j0 + 1, s["place"])
    sset = [t for t, d in rs if d < 0][0]; srise = [t for t, d in rs if d > 0][0]
    return sset, srise

def hour_of_night(j, sset, srise):
    return (j - sset)/(srise - sset)*12

def stated_moment(s, sset, srise):
    n, edge = s["hour"]
    return sset + ((n if edge == "end" else n - 1)/12.0)*(srise - sset)

def compute(s, dt=None):
    astro.DELTA_T = delta_t(s["year"]) if dt is None else dt
    sset, srise = night(s)
    t = stated_moment(s, sset, srise)
    out = dict(dt=astro.DELTA_T, sset=sset, srise=srise, t=t, stars=[])
    for st in PLEIADES:
        e = events(st, sset - 0.1, srise, s["place"])
        sep, sd, pa = offset(st, t, s["place"])
        east = sep*60*sin(pa); north = sep*60*cos(pa)
        out["stars"].append(dict(st=st, e=e, sep=sep*60, sd=sd*60, east=east, north=north))
    out["illum"] = moon_illum(t); out["alt"] = seen_altaz("Moon", t, s["place"])
    out["limb"] = bright_limb_pa(t, s["place"])
    astro.DELTA_T = 69.2
    return out


def frame(s, dt):
    """Text picture at the stated moment, centred between Alcyone and the Moon."""
    astro.DELTA_T = dt
    sset, srise = night(s); t = stated_moment(s, sset, srise)
    ar, ad = star_apparent(PLEIADES[0][1], PLEIADES[0][2], t)
    mr, md, _ = moon_topo(t, s["place"])
    pic = picture(t, s["place"], stars=[x for x in PLEIADES if x[0] != "22 Tauri"], Hh=31, centre=(ar - 0.25, (ad + md)/2))
    astro.DELTA_T = 69.2
    return pic

def table(s, dts):
    """One row per star that is covered under any of the Delta T values."""
    P = s["place"]; runs = [compute(s, dt) for dt in dts]
    rows = ["| star | mag | " + " | ".join(f"ΔT {dt:.0f} s" for dt in dts) + " |", "|---|---|" + "---|"*len(dts)]
    for k, st in enumerate(PLEIADES):
        cells = []
        for r in runs:
            e = r["stars"][k]["e"]
            if e["miss"] is not None: cells.append(f"missed by {e['miss']*60:.0f}′")
            else:
                h = lambda t: f"{local(t,P)} ({hour_of_night(t, r['sset'], r['srise']):.2f})"
                cells.append(f"{h(e['D'])} to {h(e['R'])}")
        if any("to" in c for c in cells) or st[0] in ("Alcyone", "Atlas", "Pleione"):
            rows.append(f"| {st[0]} | {st[3]:.1f} | " + " | ".join(cells) + " |")
    return "\n".join(rows), runs

def write():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    out = [open(os.path.join(here, "old_intro.md")).read().rstrip(), ""]
    for s in SIGHTINGS:
        dts = [delta_t(s["year"]), delta_t_parabola(s["year"])] + ([11750.0] if s["key"] == "timocharis" else [])
        tab, runs = table(s, sorted(dts, reverse=True))
        r = compute(s); P = s["place"]
        n, edge = s["hour"]
        out += [f"## {s['who']}, {s['where']}, {s['label']}", "",
                open(os.path.join(here, f"old_{s['key']}_report.md")).read().rstrip(), "",
                f"Computed for {P[0]:.2f}° N, {P[1]:.2f}° E. Sunset {local(r['sset'],P)}, sunrise {local(r['srise'],P)} "
                f"local mean time, so an hour of that night was {(r['srise']-r['sset'])*24*60/12:.0f} minutes and the "
                f"{edge} of the third hour was {local(r['t'],P)}. The Moon was then {r['illum']*100:.0f}% lit, "
                f"{r['alt'][0]:.0f}° up in the {'west' if r['alt'][1] > 180 else 'east-southeast'}.", "",
                "Covered from, to (local mean time; in brackets, hours of the night since sunset):", "", tab, "",
                f"At the {edge} of the third hour, with ΔT {delta_t(s['year']):.0f} s. North is up, east is left; `#` is the Moon's lit edge, `:` its dark edge; a name in brackets is behind the Moon:",
                "", "```", frame(s, delta_t(s["year"])), "```", "",
                open(os.path.join(here, f"old_{s['key']}_after.md")).read().rstrip(), ""]
    import old2
    out += [old2.rest()]
    out += [open(os.path.join(here, "old_outro.md")).read().rstrip(), ""]
    open(os.path.join(here, "old.md"), "w").write("\n".join(out))

if __name__ == "__main__":
    write()
