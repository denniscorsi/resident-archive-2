"""chart.py -- a text panorama of the sky from east through south to west."""
from astro import *

# name, RA (hours), Dec (deg), J2000 -- typed from memory, good to a few arcminutes
STARS = [
 ("Sirius",6.752,-16.72),("Arcturus",14.261,19.18),("Vega",18.616,38.78),("Capella",5.278,46.00),
 ("Rigel",5.242,-8.20),("Procyon",7.655,5.22),("Betelgeuse",5.919,7.41),("Altair",19.846,8.87),
 ("Aldebaran",4.599,16.51),("Spica",13.420,-11.16),("Antares",16.490,-26.43),("Pollux",7.755,28.03),
 ("Fomalhaut",22.961,-29.62),("Deneb",20.690,45.28),("Regulus",10.140,11.97),("Castor",7.577,31.89),
 ("Bellatrix",5.419,6.35),("Elnath",5.438,28.61),("Alnilam",5.604,-1.20),("Alpheratz",0.140,29.09),
 ("Hamal",2.120,23.46),("Pleiades",3.791,24.11),("Denebola",11.818,14.57),("Mirfak",3.405,49.86),
 ("Alhena",6.629,16.40),("Diphda",0.727,-17.99),("Enif",21.736,9.88),("Markab",23.079,15.21),
 ("Scheat",23.063,28.08),("Algenib",0.221,15.18),
]

def star_altaz(ra_h, dec, j, place=PLACE):
    T = T_of(j); e0 = obliquity(0)
    ra = ra_h*15
    lam = atan2(sin(ra)*cos(e0) + tan(dec)*sin(e0), cos(ra))       # to J2000 ecliptic
    bet = asin(sin(dec)*cos(e0) - cos(dec)*sin(e0)*sin(ra))
    ra, dec = ecl_to_equ(lam + 1.396971*T, bet, T)                 # precess, back to equator
    H = wrap180(gast(j) + place[1] - ra)
    alt = asin(sin(place[0])*sin(dec) + cos(place[0])*cos(dec)*cos(H))
    az = norm(atan2(sin(H), cos(H)*sin(place[0]) - tan(dec)*cos(place[0])) + 180)
    return alt, az

def sky(j, az0=80, az1=280, top=80, dx=2.0, dy=4.0):
    W = int((az1 - az0)/dx) + 1; Hh = int(top/dy) + 1
    grid = [[" "]*W for _ in range(Hh)]
    things = [("Moon", "O") + seen_altaz("Moon", j)]
    things += [(p, "@") + altaz(p, j) for p in PLANETS[:5]]
    things += [(n, "*") + star_altaz(r, d, j) for n, r, d in STARS]
    placed = []; off = []
    compass = ["north","north-northeast","northeast","east-northeast","east","east-southeast","southeast",
               "south-southeast","south","south-southwest","southwest","west-southwest","west",
               "west-northwest","northwest","north-northwest"]
    for name, glyph, alt, az in things[:6]:
        if alt >= 0.5 and not (az0 <= az <= az1 and alt <= top):
            where = "nearly overhead" if alt > top else f"{alt:.0f}° up in the {compass[int((az+11.25)//22.5) % 16]}"
            off.append(f"{name} is outside the frame, {where}.")
    for name, glyph, alt, az in things:                 # glyphs first, so labels never hide one
        if not (0.5 <= alt <= top and az0 <= az <= az1): continue
        r = Hh - 1 - int(round(alt/dy)); c = int(round((az - az0)/dx))
        if grid[r][c] == " ": grid[r][c] = glyph; placed.append((name, r, c))
    for name, r, c in placed:
        right = c + 2
        if right + len(name) <= W and all(ch == " " for ch in grid[r][c+1:right+len(name)+1]):
            grid[r][right:right+len(name)] = name
        elif c - 1 - len(name) >= 0 and all(ch == " " for ch in grid[r][c-2-len(name):c]):
            grid[r][c-1-len(name):c-1] = name
    lines = []
    for i, row in enumerate(grid):
        alt = (Hh - 1 - i)*dy
        lines.append((f"{alt:2.0f}° " if alt % 20 == 0 else "    ") + "".join(row).rstrip())
    lines.append("    " + "-"*W)
    lab = [" "]*W
    for az, n in ((90,"E"),(135,"SE"),(180,"S"),(225,"SW"),(270,"W")):
        c = int((az - az0)/dx); lab[c:c+len(n)] = n
    lines.append("    " + "".join(lab).rstrip())
    return "\n".join(lines + off)

if __name__ == "__main__":
    for h in (18, 30):
        print(sky(jd(datetime(2026,12,16,tzinfo=EST)) + h/24)); print()
