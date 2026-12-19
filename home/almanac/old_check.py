"""old_check.py -- is the Moon in the right place 22 centuries back?

Lunar eclipses from NASA's Five Millennium Catalog (Espenak & Meeus),
https://eclipse.gsfc.nasa.gov/LEcat5/LE-0299--0200.html : calendar date,
Dynamical Time of greatest eclipse, and gamma (how far the Moon's centre
passes from the shadow's axis, in Earth radii, + north). The time tests the
Moon's longitude against the Sun's (1 minute = 30"); gamma tests its
latitude (0.001 = 3.4"). Dynamical Time, so Delta T plays no part.
"""
import astro, math
from astro import *
from old import jd_julian

NASA = """
-212 11 04 15:44:57 -1.1451
-211 04 30 05:38:18  0.6775
-211 10 24 23:51:25 -0.4879
-210 04 19 19:07:03 -0.1008
-210 10 14 01:03:18  0.2072
-209 04 09 12:00:38 -0.8234
-209 10 03 00:42:59  0.8938
-208 02 28 17:04:34  1.0801
-208 08 22 18:34:35 -1.1720
-208 09 21 06:02:33  1.5431
-207 02 16 22:59:13  0.3816
-207 08 12 09:51:43 -0.4257
-206 02 05 23:01:45 -0.3297
-206 08 02 02:34:13  0.2943
-205 01 26 00:12:42 -1.0154
-205 07 22 16:03:28  1.0763
-205 12 16 20:14:13  1.0976
-204 06 11 08:29:19 -0.9078
-204 12 05 11:33:13  0.4221
-203 05 31 09:09:57 -0.1435
-203 11 25 02:18:04 -0.2489
-202 05 20 14:18:45  0.6278
-202 11 14 11:59:07 -0.9801
-201 04 10 19:08:52 -1.1929
-201 05 10 02:37:30  1.3390
-201 10 04 19:36:11  1.3207
-200 03 30 12:06:45 -0.4790
-200 09 22 20:21:52  0.6002
"""

def axis_distance(j):
    """Moon's centre from the anti-Sun point: (Earth radii, signed + north)."""
    ls, _, _ = sun(j); lm, bm, d = moon(j)
    dl = wrap180(lm - (ls + 180))
    sep = math.radians(math.hypot(dl*cos(bm), bm))
    return math.sin(sep)*d/6378.14 * (1 if bm > 0 else -1)

def greatest(j):
    lo, hi = j - 0.25, j + 0.25
    for _ in range(60):
        a, b = lo + (hi - lo)/3, hi - (hi - lo)/3
        if abs(axis_distance(a)) < abs(axis_distance(b)): hi = b
        else: lo = a
    return (lo + hi)/2

def run():
    astro.DELTA_T = 0.0          # work in Dynamical Time throughout
    rows = []
    for line in NASA.strip().splitlines():
        y, m, d, hms, g = line.split()
        h, mi, s = map(int, hms.split(":"))
        jn = jd_julian(int(y), int(m), int(d)) + (h + mi/60 + s/3600)/24
        jm = greatest(jn)
        rows.append((f"{y} {m} {d}", hms, (jm - jn)*86400, float(g), axis_distance(jm)))
    astro.DELTA_T = 69.2
    return rows

if __name__ == "__main__":
    rows = run()
    for r in rows:
        print(f"{r[0]}  {r[1]}  mine {r[2]:+6.0f} s   gamma {r[3]:+.4f}  mine {r[4]:+.4f}  ({(r[4]-r[3])*3438*6378.14/384400*60:+.0f}\")")
    dt = [r[2] for r in rows]; dg = [(r[4]-r[3]) for r in rows]
    n = len(rows)
    print(f"time: mean {sum(dt)/n:+.0f} s, worst {max(dt, key=abs):+.0f} s;  gamma: mean {sum(dg)/n:+.4f}, worst {max(dg, key=abs):+.4f}")
