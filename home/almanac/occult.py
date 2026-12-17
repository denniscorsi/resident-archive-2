"""occult.py -- when the Moon covers a star, as seen from one place on the ground.

The Moon is half a degree wide and a degree of parallax away from where the
centre of the Earth would see it, so this needs what the rest of the almanac
could do without: the observer's actual position on the spheroid, and star
places good to a few arcseconds (precession, nutation, aberration).
"""
from astro import *

# The Pleiades. J2000 RA (h, m, s), Dec (deg, ', "), visual magnitude. From memory.
PLEIADES = [
 ("Alcyone",  (3,47,29.08), (24, 6,18.5), 2.87),
 ("Atlas",    (3,49, 9.74), (24, 3,12.3), 3.63),
 ("Electra",  (3,44,52.54), (24, 6,48.0), 3.70),
 ("Maia",     (3,45,49.61), (24,22, 3.9), 3.87),
 ("Merope",   (3,46,19.57), (23,56,54.1), 4.18),
 ("Taygeta",  (3,45,12.50), (24,28, 2.2), 4.30),
 ("Pleione",  (3,49,11.22), (24, 8,12.2), 5.09),
 ("Celaeno",  (3,44,48.22), (24,17,22.1), 5.46),
 ("Asterope", (3,45,54.48), (24,33,16.2), 5.76),
 ("22 Tauri", (3,46, 2.90), (24,31,40.4), 6.43),
]
PM = (0.020, -0.045)   # the cluster's proper motion, arcsec/yr (RA*cos dec, Dec)

def star_apparent(ra_hms, dec_dms, j):
    """Apparent RA, Dec (deg) of date for a J2000 place."""
    T = T_of(j); yrs = T*100
    d0 = dec_dms[0] + dec_dms[1]/60 + dec_dms[2]/3600 + PM[1]*yrs/3600
    a0 = 15*(ra_hms[0] + ra_hms[1]/60 + ra_hms[2]/3600) + PM[0]*yrs/3600/cos(d0)
    # precession, J2000 to the mean equator of date
    zeta  = (2306.2181*T + 0.30188*T*T + 0.017998*T**3)/3600
    z     = (2306.2181*T + 1.09468*T*T + 0.018203*T**3)/3600
    theta = (2004.3109*T - 0.42665*T*T - 0.041833*T**3)/3600
    A = cos(d0)*sin(a0 + zeta)
    B = cos(theta)*cos(d0)*cos(a0 + zeta) - sin(theta)*sin(d0)
    C = sin(theta)*cos(d0)*cos(a0 + zeta) + cos(theta)*sin(d0)
    ra, dec = atan2(A, B) + z, asin(C)
    # to the ecliptic of date; add nutation and annual aberration there; back
    e = obliquity(T)
    lam = atan2(sin(ra)*cos(e) + tan(dec)*sin(e), cos(ra))
    bet = asin(sin(dec)*cos(e) - cos(dec)*sin(e)*sin(ra))
    ls = sun(j)[0]; k = 20.4955/3600
    lam += nutation(T)[0] - k*cos(ls - lam)/cos(bet)
    bet += -k*sin(ls - lam)*sin(bet)
    return ecl_to_equ(lam, bet, T)

def moon_topo(j, place=PLACE):
    """Topocentric RA, Dec and angular radius of the Moon (deg)."""
    lat, lon = place
    _, _, ra, dec, d = position("Moon", j)
    u = math.atan(0.99664719*tan(lat))
    rs, rc = 0.99664719*math.sin(u), math.cos(u)       # observer, in Earth radii
    shp = 6378.14/d
    H = gast(j) + lon - ra
    dra = atan2(-rc*shp*sin(H), cos(dec) - rc*shp*cos(H))
    dec2 = atan2((sin(dec) - rs*shp)*cos(dra), cos(dec) - rc*shp*cos(H))
    # the disc is larger from the surface than from the centre, by the ratio of distances
    x = cos(dec)*cos(H) - rc*shp; y = cos(dec)*sin(H); zz = sin(dec) - rs*shp
    ratio = math.sqrt(x*x + y*y + zz*zz)
    return ra + dra, dec2, asin(0.2725076*shp/ratio)

def offset(star, j, place=PLACE):
    """(separation from the Moon's centre, Moon's radius, position angle of the star
    round the limb from celestial north through east), all in degrees."""
    mr, md, sd = moon_topo(j, place)
    sr, sdec = star_apparent(star[1], star[2], j)
    sep = math.degrees(math.acos(max(-1, min(1, sin(md)*sin(sdec) + cos(md)*cos(sdec)*cos(mr - sr)))))
    pa = norm(atan2(sin(sr - mr)*cos(sdec), cos(md)*sin(sdec) - sin(md)*cos(sdec)*cos(sr - mr)))
    return sep, sd, pa

def bright_limb_pa(j, place=PLACE):
    """Position angle of the middle of the Moon's sunlit edge."""
    mr, md, _ = moon_topo(j, place)
    _, _, sr, sd, _ = position("Sun", j)
    return norm(atan2(cos(sd)*sin(sr - mr), sin(sd)*cos(md) - cos(sd)*sin(md)*cos(sr - mr)))

def events(star, j0, j1, place=PLACE):
    """Disappearance and reappearance, or how near the miss was.
    Returns dict: D, R (jd or None), miss (deg outside the limb at closest, or None)."""
    f = lambda j: (lambda s: s[0] - s[1])(offset(star, j, place))
    cr = crossings(f, j0, j1, 1/1440)
    out = dict(D=None, R=None, miss=None, closest=None)
    for t, s in cr:
        out["D" if s < 0 else "R"] = t
    # closest approach by scanning
    best = min(((f(j0 + k*(j1 - j0)/2000), j0 + k*(j1 - j0)/2000) for k in range(2001)))
    out["closest"] = best[1]; out["depth"] = -best[0]
    if not cr: out["miss"] = best[0]
    return out

def describe(star, t, place=PLACE):
    """Where on the limb, and whether that part of the limb is lit."""
    sep, sd, pa = offset(star, t, place)
    lit = abs(wrap180(pa - bright_limb_pa(t, place))) < 90
    return pa, lit

def picture(j, place=PLACE, stars=PLEIADES, dx=1.25, dy=2.5, W=92, Hh=25, centre=(57.0, 24.33)):
    """The cluster with the Moon's disc over it. North up, east left. dx, dy arcminutes per character."""
    grid = [[" "]*W for _ in range(Hh)]
    def xy(ra, dec):
        return (W/2 - (ra - centre[0])*cos(centre[1])*60/dx, Hh/2 - (dec - centre[1])*60/dy)
    mr, md, sd = moon_topo(j, place); mx, my = xy(mr, md); R = sd*60
    bl = bright_limb_pa(j, place)
    for r in range(Hh):
        for c in range(W):
            ex, ny = -(c - mx)*dx, -(r - my)*dy            # arcmin east, north of Moon's centre
            d = math.hypot(ex, ny)
            if abs(d - R) < 0.9:
                pa = norm(atan2(ex, ny))
                grid[r][c] = "#" if abs(wrap180(pa - bl)) < 90 else ":"
    for st in stars:
        sr, sdec = star_apparent(st[1], st[2], j); x, y = xy(sr, sdec)
        c, r = int(round(x)), int(round(y))
        if not (0 <= r < Hh and 0 <= c < W): continue
        hidden = offset(st, j, place)[0] < sd
        label = ("(" + st[0] + ")") if hidden else ("* " + st[0])
        for k, ch in enumerate(label):
            if 0 <= c + k < W: grid[r][c + k] = ch
    return "\n".join("".join(row).rstrip() for row in grid)

if __name__ == "__main__":
    j0 = jd(datetime(2026,12,21,12,tzinfo=EST)); j1 = j0 + 0.5
    hms = lambda t: from_jd(t).strftime("%H:%M:%S") if t else "   —    "
    for st in PLEIADES:
        e = events(st, j0, j1)
        if e["miss"] is not None:
            print(f"{st[0]:9} {st[3]:.2f}  missed by {e['miss']*60:.1f}' at {hms(e['closest'])}")
        else:
            x = []
            for k in ("D", "R"):
                t = e[k]; pa, lit = describe(st, t)
                x.append(f"{k} {hms(t)} PA {pa:3.0f} {'bright' if lit else 'dark  '} limb, Moon {seen_altaz('Moon',t)[0]:4.1f}° up, Sun {altaz('Sun',t)[0]:+5.1f}°")
            print(f"{st[0]:9} {st[3]:.2f}  " + "; ".join(x) + f"; depth {e['depth']*60:.1f}'")
