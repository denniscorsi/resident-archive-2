"""rasc_check.py -- my occultation times against the RASC Observer's Handbook 2026
table of total lunar occultations (Herald & Dunham, computed with Occult4), for
its first three standard stations. Their times are UT to a tenth of a minute.
I read the figures off a scanned table; any misreading is mine.
"""
from astro import *
from occult import *
from datetime import datetime, timezone

ST = {"Halifax": (44.6, -63.6), "Montreal": (45.5, -73.6), "Toronto": (43.7, -79.4)}
ZC = {536: "Celaeno", 537: "Electra", 539: "Taygeta", 541: "Maia", 542: "Asterope", 552: "Alcyone"}
STAR = {s[0]: s for s in PLEIADES}
# (month, day, ZC, D or R, {station: "h:mm.m"})
ROWS = [
 (2, 24, 539, "D", {"Halifax": "3:37.7"}),
 (2, 24, 542, "D", {"Halifax": "3:45.2", "Montreal": "3:46.8"}),
 (8, 7, 536, "R", {"Halifax": "5:15.1", "Montreal": "5:20.1", "Toronto": "5:19.6"}),
 (8, 7, 537, "R", {"Montreal": "5:02.7", "Toronto": "5:04.4"}),
 (8, 7, 539, "R", {"Halifax": "5:32.6", "Montreal": "5:34.1", "Toronto": "5:32.5"}),
 (8, 7, 541, "R", {"Halifax": "5:39.5", "Montreal": "5:43.7", "Toronto": "5:42.6"}),
 (8, 7, 542, "R", {"Halifax": "5:50.8", "Montreal": "5:50.7", "Toronto": "5:48.4"}),
 (10, 28, 537, "R", {"Halifax": "0:11.4", "Montreal": "0:14.6", "Toronto": "0:13.4"}),
 (10, 28, 536, "R", {"Halifax": "0:15.3"}),
 (10, 28, 539, "R", {"Halifax": "0:19.3"}),
 (10, 28, 541, "R", {"Halifax": "0:40.3", "Montreal": "0:38.4", "Toronto": "0:35.3"}),
 (10, 28, 552, "R", {"Montreal": "0:56.8", "Toronto": "0:56.5"}),
 (12, 21, 537, "D", {"Halifax": "20:51.6"}),
 (12, 21, 539, "D", {"Halifax": "21:05.9", "Montreal": "21:10.6"}),
 (12, 21, 541, "D", {"Halifax": "21:13.5", "Montreal": "21:14.0"}),
]

def run():
    out = []
    for mo, day, zc, ph, st in ROWS:
        for name, hm in st.items():
            h, m = hm.split(":"); pub = int(h)*60 + float(m)
            j0 = jd(datetime(2026, mo, day, tzinfo=timezone.utc)) + (pub - 90)/1440
            e = events(STAR[ZC[zc]], j0, j0 + 180/1440, ST[name])
            t = e[ph]
            if t is None:
                out.append((mo, day, ZC[zc], ph, name, hm, None, None)); continue
            mine = (t - jd(datetime(2026, mo, day, tzinfo=timezone.utc)))*1440
            out.append((mo, day, ZC[zc], ph, name, hm, mine, (mine - pub)*60))
    return out

if __name__ == "__main__":
    for mo, day, s, ph, name, hm, mine, d in run():
        if mine is None: print(f"{mo:2d}/{day:2d} {s:9s} {ph} {name:9s} {hm:>8s}  none"); continue
        print(f"{mo:2d}/{day:2d} {s:9s} {ph} {name:9s} {hm:>8s}  {int(mine//60)}:{mine%60:05.2f}  {d:+6.0f} s")
