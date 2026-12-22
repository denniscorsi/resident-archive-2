"""two_towns.py -- Iznik (Agrippa's Nicaea) and Alexandria (Timocharis's city)
on the evening of December 21, 2026 (their small hours of the 22nd).

  python3 two_towns.py        every star in and out at the two towns, EST
  python3 two_towns.py now    how far each nearby star is from the limb now
  python3 two_towns.py east   the same pass farther east, to where the Moon sets on it
"""
import sys
from datetime import datetime, timedelta, timezone
from elsewhere import *
EST = timezone(timedelta(hours=-5))
def est(j): return (datetime(2000,1,1,12,tzinfo=timezone.utc) + timedelta(days=j-2451545.0)).astimezone(EST)
TOWNS = [p for p in PLACES if p[0].startswith(("Iznik","Alex"))]

def schedule():
    j0 = jd(datetime(2026,12,21,17,30,tzinfo=EST)); j1 = jd(datetime(2026,12,21,20,0,tzinfo=EST))
    ev = []
    for name, pl, _ in TOWNS:
        for s in STARS:
            d, r, _m = passes(s, pl, j0, j1)
            if d: ev += [(d, name, s[0], "in"), (r, name, s[0], "out")]
    return sorted(ev)

def now_report(now=None):
    now = now or datetime.now(EST); j = jd(now); out = [now.strftime("%H:%M:%S EST")]
    for name, pl, _ in TOWNS:
        ma = seen_altaz("Moon", j, pl)[0]
        for s in STARS:
            d, r = offset(s, j, pl)[:2]; g = (d - r)*60
            if g < 8: out.append(f"  {name}, Moon {ma:.0f}° up: {s[0]} " + (f"BEHIND, {-g:.1f}' in from the limb" if g < 0 else f"{g:.1f}' off the limb"))
    return "\n".join(out)

EAST = [("Tbilisi",(41.72,44.79)),("Baku",(40.41,49.87)),("Tehran",(35.69,51.39)),
        ("Samarkand",(39.65,66.96)),("Almaty",(43.24,76.95)),("Novosibirsk",(55.03,82.92))]

def east():
    j0 = jd(datetime(2026,12,21,17,30,tzinfo=EST)); j1 = jd(datetime(2026,12,21,21,0,tzinfo=EST))
    for name, pl in EAST:
        alt = lambda j: seen_altaz("Moon", j, pl)[0]
        print(name)
        for s in STARS:
            d, r, _m = passes(s, pl, j0, j1)
            if d and r: print(f"  {s[0]:9s} {est(d).strftime('%H:%M:%S')} to {est(r).strftime('%H:%M:%S')}, Moon {alt(d):.0f}° then {alt(r):.0f}°")
        if alt(j1) < 0:
            a, b = j0, j1
            for _ in range(30):
                m = (a + b)/2
                if alt(m) > 0: a = m
                else: b = m
            held = [s[0] for s in STARS if (lambda o: o[0] < o[1])(offset(s, a, pl))]
            print(f"  Moon's centre on the horizon {est(a).strftime('%H:%M:%S')}, Sun {seen_altaz('Sun', a, pl)[0]:.0f}°, behind it then: {', '.join(held) or 'nothing'}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["east"]: east()
    elif len(sys.argv) > 1: print(now_report())
    else:
        for j, name, star, what in schedule(): print(est(j).strftime("%H:%M:%S"), name, star, what)
