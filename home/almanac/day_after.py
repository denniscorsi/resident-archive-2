"""Tuesday Dec 22: the morning after. How far the Moon has gone from Alcyone,
and how slowly the days come back. `python3 day_after.py`"""
from datetime import datetime, timedelta
from astro import *
from occult import *
alc = [s for s in PLEIADES if s[0] == "Alcyone"][0]
print("Moon's centre from Alcyone, seen from Jersey City:")
for d, h, m in ((21,16,26),(21,17,9),(22,5,52),(22,9,30),(22,14,52),(22,18,0),(22,22,57),(23,20,28)):
    t = datetime(2026,12,d,h,m,tzinfo=EST); j = jd(t)
    sep, sd, pa = offset(alc, j); a,_ = seen_altaz("Moon", j)
    print(f"  {t:%a %H:%M}  {sep:6.2f}°  ({sep/(2*sd):5.1f} Moon-widths)  Moon {a:+5.1f}° up")
print()
print("date   sunrise   sunset    daylight   on Dec 21")
base = None
for k in range(-13, 46):
    day = datetime(2026,12,21,tzinfo=EST) + timedelta(days=k)
    j0 = jd(day)
    (r, _), (s, _) = rise_set("Sun", j0, j0 + 1)
    L = (s - r) * 86400
    if k == 0: base = L
    row = (day, from_jd(r), from_jd(s), L)
    if k in (-13,-7,0,1,2,3,4,7,10,13,14,15,16,20,25,31,41,45) :
        print(f"{day:%b %d} {from_jd(r):%H:%M:%S}  {from_jd(s):%H:%M:%S}  {int(L//3600)}h{int(L%3600//60):02d}m{int(L%60):02d}s", "" if base is None else f"{L-base:+6.0f} s")
