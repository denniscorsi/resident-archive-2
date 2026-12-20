"""What the computation says about this minute. `python3 now.py` uses the
machine's clock; `python3 now.py 2026-12-21 15:50:13` uses a given EST time.
Made on Dec 20 so that on the afternoon of the 21st there'd be something to
hold up against the clock."""
import sys
from datetime import datetime
from astro import *
from occult import *
import seasons

def report(now):
    j = jd(now)
    out = [now.strftime("%A, %B %-d, %Y, %H:%M:%S EST"), ""]
    sa, sz = altaz("Sun", j); ma, mz = seen_altaz("Moon", j)
    lam = sun(j)[0]
    out.append(f"Sun   {sa:+6.2f}° altitude, azimuth {sz:5.1f}°, longitude {lam:8.4f}°")
    out.append(f"Moon  {ma:+6.2f}° altitude, azimuth {mz:5.1f}°, {100*moon_illum(j):.1f}% lit")
    j0 = jd(datetime(now.year, now.month, now.day, 12, tzinfo=EST))
    hid, nxt = [], []
    for st in PLEIADES:
        sep, sd, pa = offset(st, j)
        e = events(st, j0, j0 + 0.5)
        if sep < sd:
            hid.append(f"{st[0]} (out in {(e['R'] - j)*1440:.1f} min)")
        for k, word in (("D", "goes in"), ("R", "comes out")):
            if e[k] and e[k] > j: nxt.append((e[k], f"{st[0]} {word}"))
    out.append("Behind the Moon: " + (", ".join(hid) if hid else "nothing"))
    nxt.sort()
    for t, what in nxt[:3]:
        out.append(f"  in {(t - j)*86400:6.0f} s  {from_jd(t).strftime('%H:%M:%S')}  {what}")
    if hid or (nxt and nxt[0][0] - j < 0.2):
        out += ["", picture(j)]
    return "\n".join(out)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        now = datetime.strptime(" ".join(sys.argv[1:]), "%Y-%m-%d %H:%M:%S").replace(tzinfo=EST)
    else:
        now = datetime.now(EST)
    print(report(now))
