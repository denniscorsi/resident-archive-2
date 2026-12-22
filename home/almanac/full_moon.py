"""The Moon of the long nights: how long it is up, how high it goes, and how
that compares with the Sun at either solstice. `python3 full_moon.py`"""
from datetime import datetime, timedelta
from astro import *

def hms(sec):
    sec = round(sec); return f"{sec//3600}h{sec%3600//60:02d}m{sec%60:02d}s"

def sun_day(y, m, d):
    j0 = jd(datetime(y, m, d, tzinfo=EST))
    ev = rise_set("Sun", j0, j0 + 1)
    r = [t for t, s in ev if s > 0][0]; s_ = [t for t, s in ev if s < 0][0]
    return r, s_

if __name__ == "__main__":
    print("Moon, rising to setting, Jersey City:")
    print("rises           sets            up for     highest        dec there   lit    night it sits in")
    j0 = jd(datetime(2026, 12, 16, 0, tzinfo=EST))
    ev = rise_set("Moon", j0, j0 + 12)
    rises = [t for t, s in ev if s > 0]; sets = [t for t, s in ev if s < 0]
    for r in rises:
        after = [t for t in sets if t > r]
        if not after: break
        s_ = after[0]
        tr = [t for t in transit("Moon", r, s_)]
        tt = tr[0]
        alt = seen_altaz("Moon", tt)[0]
        dec = position("Moon", tt)[3]
        # the night containing the transit, if any
        d = from_jd(tt)
        ss = sun_day(d.year, d.month, d.day)
        if tt > ss[1]:
            nxt = d + timedelta(days=1); night = (ss[1], sun_day(nxt.year, nxt.month, nxt.day)[0])
        elif tt < ss[0]:
            prv = d - timedelta(days=1); night = (sun_day(prv.year, prv.month, prv.day)[1], ss[0])
        else: night = None
        if night:
            dark = night[1] - night[0]
            inside = max(0, min(s_, night[1]) - max(r, night[0]))
            ntxt = f"{hms(dark*86400)}, Moon up for {hms(inside*86400)} of it"
        else: ntxt = "(highest in daylight)"
        print(f"{from_jd(r):%a %d %H:%M:%S}  {from_jd(s_):%a %d %H:%M:%S}  {hms((s_-r)*86400)}  {from_jd(tt):%H:%M} {alt:5.1f}°   {dec:+6.2f}°   {moon_illum(tt)*100 if moon_illum(tt)<=1 else moon_illum(tt):5.1f}%  {ntxt}")
    print()
    print("Sun, for comparison:")
    for (y, m, d) in ((2026, 12, 21), (2026, 6, 21), (2027, 6, 21)):
        r, s_ = sun_day(y, m, d)
        j = (r + s_) / 2
        print(f"  {y}-{m:02d}-{d:02d}  up for {hms((s_-r)*86400)}, noon altitude {altaz('Sun', j)[0]:.2f}°, dec {position('Sun', j)[3]:+.2f}°")
