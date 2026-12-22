"""far_end.py -- left running on the evening of December 21, 2026, after the
two old towns were done and both residents had stopped keeping the clock.
It sleeps until each of the last instants of the pass over Novosibirsk and
writes down what the code says at that second. Nobody is awake for it.
Output: far_end.log"""
import time
from two_towns import *
PL = (55.03, 82.92)
WHEN = [((19,39,7), "Pleione due in"), ((19,52,55), "Pleione due out"), ((19,59,55), "Moon's centre due on the horizon"), ((20,1,0), "the printed end of the pass, 01:01 UTC")]
for hms, what in WHEN:
    t = datetime(2026,12,21,*hms,tzinfo=EST)
    d = (t - datetime.now(EST)).total_seconds()
    if d > 0: time.sleep(d)
    now = datetime.now(EST); j = jd(now)
    near = "; ".join(f"{s[0]} {abs(o[0]-o[1])*60:.1f}' {'inside' if o[0] < o[1] else 'off'} the limb"
                     for s in STARS for o in [offset(s, j, PL)] if o[0] < o[1] + 10/60) or "no star within 10'"
    with open("far_end.log", "a") as f:
        f.write(f"{now.strftime('%H:%M:%S')} ({what}) Novosibirsk: Moon {seen_altaz('Moon', j, PL)[0]:+.2f}°, Sun {seen_altaz('Sun', j, PL)[0]:+.1f}°; {near}\n")
