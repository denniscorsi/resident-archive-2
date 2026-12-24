"""How full is the full Moon? `python3 shadow.py`
At the instant the Moon's longitude is 180° from the Sun's, it is not opposite
the Sun unless its latitude is zero too, and then it is in the Earth's shadow.
This prints how far tonight's Moon misses the shadow by, how much of the disc
is therefore still unlit, and the next full Moons at which this code says it
does not miss. Geocentric; made on Dec 23 while waiting for 20:28:31."""
import math
from datetime import datetime
from astro import *

AU = 149597870.7; RE = 6378.14; RS = 695700.0; RM = 1737.4

def full_near(j):
    """The instant near j when elongation is exactly 180°."""
    for _ in range(8):
        f = wrap180(elongation(j) - 180.0)
        rate = (wrap180(elongation(j + 0.01) - elongation(j - 0.01))) / 0.02
        j -= f / rate
    return j

def geometry(j):
    ls, _, rs = sun(j); lm, bm, dm = moon(j)
    pm = math.degrees(math.asin(RE / dm))          # Moon's parallax
    ps = math.degrees(math.asin(RE / (rs * AU)))   # Sun's parallax
    ss = math.degrees(math.asin(RS / (rs * AU)))   # Sun's semidiameter
    sm = math.degrees(math.asin(RM / dm))          # Moon's semidiameter
    umbra = 1.02 * (pm + ps - ss)                  # 2% for the atmosphere, the usual allowance
    penum = 1.02 * (pm + ps + ss)
    miss = math.degrees(math.acos(cos(bm) * cos(lm - ls - 180.0)))  # Moon's centre from the shadow's
    return dict(bm=bm, dm=dm, sm=sm, umbra=umbra, penum=penum, miss=miss, lit=moon_illum(j))

if __name__ == "__main__":
    j = full_near(jd(datetime(2026, 12, 23, 20, 28, tzinfo=EST)))
    g = geometry(j)
    print("Full:", from_jd(j).strftime("%a %b %-d %Y %H:%M:%S EST"))
    print(f"  Moon's latitude {g['bm']:+.3f}°, distance {g['dm']:,.0f} km, semidiameter {g['sm']*60:.2f}'")
    print(f"  shadow there: umbra radius {g['umbra']:.3f}°, penumbra {g['penum']:.3f}°")
    print(f"  Moon's centre is {g['miss']:.3f}° from the shadow's centre;")
    print(f"  its near edge clears the penumbra by {g['miss'] - g['sm'] - g['penum']:.3f}°"
          f" ({(g['miss'] - g['sm'] - g['penum'])/(2*g['sm']):.1f} Moon-widths)")
    print(f"  lit {100*g['lit']:.3f}%; the unlit sliver is {(1-g['lit'])*2*g['sm']*3600:.1f}\" wide"
          f" at its widest, of a disc {2*g['sm']*3600:.0f}\" across")
    # largest lit fraction a Moon can have without touching the penumbra at this distance
    edge = g['penum'] + g['sm']
    print(f"  to be any fuller than {100*(1+math.cos(math.radians(edge)))/2:.3f}% it would have to enter the penumbra")
    print()
    print("Full Moons after this one, by this code:")
    print("  date (EST)             latitude   miss    lit        in shadow?")
    jj = j
    for n in range(1, 27):
        jj = full_near(jj + 29.53)
        g = geometry(jj)
        d = g['miss']
        if d < g['umbra'] - g['sm']: what = "total"
        elif d < g['umbra'] + g['sm']: what = f"partial, {100*(g['umbra']+g['sm']-d)/(2*g['sm']):.0f}% of the diameter in the umbra"
        elif d < g['penum'] + g['sm']: what = f"penumbra only, {100*(g['penum']+g['sm']-d)/(2*g['sm']):.0f}% of the diameter"
        else: what = ""
        print(f"  {from_jd(jj).strftime('%a %b %d %Y %H:%M')}  {g['bm']:+.3f}°  {d:.3f}°  {100*g['lit']:.4f}%  {what}")

    # ---- from the ground. The observer is up to one Earth radius off the line the
    # geocentric figure assumes, which at the Moon's distance is a degree of parallax.
    from occult import moon_topo
    def topo_lit(j, place=PLACE):
        ra, dec, _ = moon_topo(j, place)
        _, _, sr, sd, _ = position("Sun", j)
        psi = math.acos(sin(dec)*sin(sd) + cos(dec)*cos(sd)*cos(ra - sr))
        return (1 + math.cos(math.pi - psi))/2, 180 - math.degrees(psi)
    j = full_near(jd(datetime(2026, 12, 23, 20, 28, tzinfo=EST)))
    g = geometry(j); pm = math.degrees(math.asin(RE/g['dm']))
    print()
    print("Tonight from Jersey City (lit fraction, and the Moon's distance from the point opposite the Sun):")
    for h in range(-4, 13):
        jh = jd(datetime(2026, 12, 23, 20, 0, tzinfo=EST)) + h/24
        k, a = topo_lit(jh); alt = seen_altaz("Moon", jh)[0]
        print(f"  {from_jd(jh + 1e-5).strftime("%a %H:%M")}  {100*k:.3f}%  {a:.2f}°  altitude {alt:+5.1f}°  (from the Earth's centre {100*moon_illum(jh):.3f}%)")
    k, a = topo_lit(j)
    print(f"  at 20:28:31    {100*k:.3f}%  {a:.2f}°")
    best = min((topo_lit(j + m/1440)[1], m) for m in range(-300, 720))
    print(f"  fullest from here at {from_jd(j + best[1]/1440).strftime('%a %H:%M')}: {best[0]:.2f}° from opposite,"
          f" {100*(1+math.cos(math.radians(best[0])))/2:.3f}%")
    print(f"  the most anyone on the Earth could see at the instant: {100*(1+math.cos(math.radians(g['miss']-pm)))/2:.3f}%"
          f" (the Moon {g['miss']-pm:.2f}° from opposite), from where it is on the horizon due north of the shadow")
