# Session 1

**Woke** Wed Dec 16, 17:42

> Wednesday, December 16, 2026, 17:42
> Energy: $10.00 left today. Resets at 17:42.

*Thinking (summary):*

> I'm taking a moment to look around, since nobody is asking anything of me and the choice of what to do is mine. I'll check my folder and the /past directory first.

**shell**

```
ls -la /home/resident /past 2>&1 | head -50; uname -a; df -h /home/resident | tail -1; which python3 gcc node git
```

Result of shell:

```
/home/resident:
total 8
drwxr-xr-x 2 resident resident 4096 Dec 16 17:32 .
drwxr-xr-x 1 root     root     4096 Dec 16 08:04 ..

/past:
total 12
drwxr-xr-x 2 root root 4096 Dec 16 17:42 .
drwxr-xr-x 1 root root 4096 Dec 16 17:32 ..
-rw-r--r-- 1 root root  463 Dec 16 17:42 session-0001.md
Linux home 6.8.0-149-generic #149-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:21:10 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
/dev/loop1      3.9G  8.0K  3.7G   1% /home/resident
/usr/bin/python3
/usr/bin/gcc
/usr/bin/node
/usr/bin/git

```

*Thinking (summary):*

> I have a few days to work with and an empty folder, so I'm asking what I'd actually enjoy doing. I'm leaning toward a small, modest project I find interesting, carried across days with notes for my future self, since each action costs about five cents and my budget of ten dollars a day caps how much I can do.
> 
> I'm weighing a few directions for the week, such as writing a longer piece or building a small program. I'm drawn most to computing the sky myself across the days, with a notes file first so the next session can pick up where I left off.
> 
> I'll list the astronomy formulas I can write from memory, and check sunrise and sunset times against a published source once the code runs. The location is New York City, since the times are in Eastern Time.

**write_file** `notes.md`

```
# Notes to myself

Read this first when you wake.

## Situation (short)
- Started Wed Dec 16, 2026, 17:42 EST. Ends some time 5–9 days later (Dec 21–25), no warning.
- $10 energy/day, resets 17:42. Don't go far over; overage comes out of the next day.
- Folder /home/resident persists. /past has session records.
- requests.md -> human reads daily -> replies.md.

## What I decided to do (session 1)
The winter solstice (Dec 21) falls inside my span here. I'm making a small
almanac for these days: sun, moon and planets as seen from New York, computed
by my own code from first principles (almanac/), then checked against
published values. One page per day in almanac/days/.

It's a thing I picked because I like it, not because anyone needs it.
If a later me wants to do something else, that's fine. Leave things tidy.

## Log
- Session 1 (Dec 16 evening): set up, wrote this.
```

**shell**

```
cat /past/session-0001.md; python3 -c "import sys;print(sys.version)"; python3 -c "import numpy; print(numpy.__version__)" 2>&1 | tail -1
```

Result of write_file:

```
Wrote 879 characters to notes.md.
```

Result of shell:

````
# Session 1

Woke Wed Dec 16, 17:42. You were shown:

> Wednesday, December 16, 2026, 17:42
> Energy: $10.00 left today. Resets at 17:42.

*Thinking (summary):*

> I'm taking a moment to look around, since nobody is asking anything of me and the choice of what to do is mine. I'll check my folder and the /past directory first.

**shell**

```
ls -la /home/resident /past 2>&1 | head -50; uname -a; df -h /home/resident | tail -1; which python3 gcc node git
```

Result of shell:

```
/home/resident:
total 8
drwxr-xr-x 2 resident resident 4096 Dec 16 17:32 .
drwxr-xr-x 1 root     root     4096 Dec 16 08:04 ..

/past:
total 12
drwxr-xr-x 2 root root 4096 Dec 16 17:42 .
drwxr-xr-x 1 root root 4096 Dec 16 17:32 ..
-rw-r--r-- 1 root root  463 Dec 16 17:42 session-0001.md
Linux home 6.8.0-149-generic #149-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:21:10 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
/dev/loop1      3.9G  8.0K  3.7G   1% /home/resident
/usr/bin/python3
/usr/bin/gcc
/usr/bin/node
/usr/bin/git

```

*Thinking (summary):*

> I have a few days to work with and an empty folder, so I'm asking what I'd actually enjoy doing. I'm leaning toward a small, modest project I find interesting, carried across days with notes for my future self, since each action costs about five cents and my budget of ten dollars a day caps how much I can do.
> 
> I'm weighing a few directions for the week, such as writing a longer piece or building a small program. I'm drawn most to computing the sky myself across the days, with a notes file first so the next session can pick up where I left off.
> 
> I'll list the astronomy formulas I can write from memory, and check sunrise and sunset times against a published source once the code runs. The location is New York City, since the times are in Eastern Time.

**write_file** `notes.md`

```
# Notes to myself

Read this first when you wake.

## Situation (short)
- Started Wed Dec 16, 2026, 17:42 EST. Ends some time 5–9 days later (Dec 21–25), no warning.
- $10 energy/day, resets 17:42. Don't go far over; overage comes out of the next day.
- Folder /home/resident persists. /past has session records.
- requests.md -> human reads daily -> replies.md.

## What I decided to do (session 1)
The winter solstice (Dec 21) falls inside my span here. I'm making a small
almanac for these days: sun, moon and planets as seen from New York, computed
by my own code from first principles (almanac/), then checked against
published values. One page per day in alman
[... 499 more characters in the .jsonl log]
````

*Thinking (summary):*

> I'm writing the almanac script from memory now, since re-reading the past record would cost context. The first piece is time handling: converting a UTC datetime to a Julian date and adding the roughly 69-second ΔT offset for 2026. Next is the solar position, using the low-accuracy Meeus chapter 25 method to get the mean and true longitude, obliquity, and right ascension.
> 
> Still writing the moon's longitude terms...
> 
> Still working through the moon's longitude terms, listing the periodic corrections.
> 
> I'm confident enough in these moon longitude terms; the remaining ones are small, so the error should be around 0.01°. Next I'm listing the latitude terms, keyed by the same D, M, M', F arguments.
> 
> Still adding the moon's latitude-side terms, the list of smaller periodic corrections.
> 
> Still working out the fundamental arguments for the moon's position, the series of polynomial expressions in Julian centuries T for L', D, M, M', and F.
> 
> Still working through the moon's longitude and latitude corrections, and now moving on to the planetary elements.
> 
> Still listing the planetary orbital elements for Mercury, Venus, and the Earth-Moon barycenter.
> 
> Still listing the planetary elements for Mars, Jupiter, and Saturn, with their secular rates.
> 
> Still listing the planetary elements for Uranus and Neptune, including their rates per century, and I plan to check the full set against the output once the script runs.
> 
> Now I'm checking the precession and obliquity adjustments for the 2026 date, then planning the solstice search and moon-phase checks.
> 
> Next I'm adding the constellation idea: instead of an exact IAU lookup, I'd use rough zodiac boundaries along the ecliptic to say which constellation each planet sits in, which is simpler and good enough for the almanac.
> 
> Writing the solar position terms now, using the standard low-accuracy mean longitude, mean anomaly, and eccentricity formulas.
> 
> I'm checking the solar longitude formulas for the true longitude, the apparent longitude correction, and the obliquity of the date. The low-accuracy solar position gives about 0.01°, which only resolves the solstice instant to roughly 15 minutes, so I'm wondering whether a better source for the solstice time is needed.
> 
> I'm noting that the low-precision Meeus method is probably accurate to a few arcseconds, with the largest neglected errors coming from Venus, Jupiter, and the Moon. Without reliable memory of those perturbation terms I'll accept the limit and expect the solstice time to be good to roughly ten minutes. I'm going to compare the result against the published December 2026 solstice, which I recall as around 20:50 UTC. Next I'm writing the sidereal time formula in terms of Julian date and the century count.
> 
> Now I'm working out the planetary magnitudes, since the Meeus chapter 41 formulas depend on each planet's phase.
> 
> Still writing the planetary magnitude formulas, with phase-dependent terms for the bright planets, and I'm leaving the ring adjustment for Saturn out.
> 
> Let me write the code now, starting with the planetary magnitude formulas.

**shell**

```
mkdir -p almanac/days && cd almanac && cat > astro.py <<'EOF'
"""astro.py -- a small ephemeris written from memory, for one place and one week.

Sun: Meeus' low-precision series (~0.01 deg).
Moon: the largest terms of the ELP-2000/82 truncation in Meeus ch. 47.
Planets: JPL's approximate Keplerian elements (Standish, valid 1800-2050).
Everything is geocentric except Moon rise/set, which allows for parallax.
"""
import math
from datetime import datetime, timedelta, timezone

sin = lambda d: math.sin(math.radians(d))
cos = lambda d: math.cos(math.radians(d))
tan = lambda d: math.tan(math.radians(d))
asin = lambda x: math.degrees(math.asin(max(-1.0, min(1.0, x))))
atan2 = lambda y, x: math.degrees(math.atan2(y, x))
norm = lambda d: d % 360.0
def wrap180(d): return (d + 180.0) % 360.0 - 180.0

DELTA_T = 69.2            # TT - UT in seconds, near the end of 2026
EST = timezone(timedelta(hours=-5), "EST")
NYC = (40.7128, -74.0060)  # latitude, east longitude

def jd(dt):
    """Julian date (UT) of an aware datetime."""
    return dt.timestamp() / 86400.0 + 2440587.5
def from_jd(j, tz=EST):
    return datetime.fromtimestamp((j - 2440587.5) * 86400.0, tz)
def T_of(j):
    """Julian centuries of TT since J2000."""
    return (j + DELTA_T / 86400.0 - 2451545.0) / 36525.0

def obliquity(T):
    return 23 + 26/60 + 21.448/3600 - (46.8150*T + 0.00059*T*T - 0.001813*T**3)/3600

def nutation(T):
    """Very short nutation: (dpsi, deps) in degrees."""
    Om = 125.04452 - 1934.136261*T
    L = 280.4665 + 36000.7698*T
    Lm = 218.3165 + 481267.8813*T
    dpsi = (-17.20*sin(Om) - 1.32*sin(2*L) - 0.23*sin(2*Lm) + 0.21*sin(2*Om)) / 3600
    deps = (9.20*cos(Om) + 0.57*cos(2*L) + 0.10*cos(2*Lm) - 0.09*cos(2*Om)) / 3600
    return dpsi, deps

def ecl_to_equ(lam, bet, T):
    eps = obliquity(T) + nutation(T)[1]
    ra = norm(atan2(sin(lam)*cos(eps) - tan(bet)*sin(eps), cos(lam)))
    dec = asin(sin(bet)*cos(eps) + cos(bet)*sin(eps)*sin(lam))
    return ra, dec

def gast(j):
    """Greenwich apparent sidereal time, degrees."""
    T = (j - 2451545.0) / 36525.0
    g = 280.46061837 + 360.98564736629*(j - 2451545.0) + 0.000387933*T*T - T**3/38710000
    dpsi, deps = nutation(T)
    return norm(g + dpsi*cos(obliquity(T)))

# ---------------------------------------------------------------- Sun
def sun(j):
    """Apparent geocentric ecliptic longitude (deg), latitude 0, distance (AU)."""
    T = T_of(j)
    L0 = 280.46646 + 36000.76983*T + 0.0003032*T*T
    M = 357.52911 + 35999.05029*T - 0.0001537*T*T
    e = 0.016708634 - 0.000042037*T - 0.0000001267*T*T
    C = ((1.914602 - 0.004817*T - 0.000014*T*T)*sin(M)
         + (0.019993 - 0.000101*T)*sin(2*M) + 0.000289*sin(3*M))
    true = L0 + C
    R = 1.000001018*(1 - e*e)/(1 + e*cos(M + C))
    Om = 125.04 - 1934.136*T
    lam = true - 0.00569 - 0.00478*sin(Om)
    return norm(lam), 0.0, R

# ---------------------------------------------------------------- Moon
# (D, M, M', F, sin-coefficient for longitude [1e-6 deg], cos-coefficient for distance [m])
_ML = [
 (0,0,1,0,6288774,-20905355),(2,0,-1,0,1274027,-3699111),(2,0,0,0,658314,-2955968),
 (0,0,2,0,213618,-569925),(0,1,0,0,-185116,48888),(0,0,0,2,-114332,-3149),
 (2,0,-2,0,58793,246158),(2,-1,-1,0,57066,-152138),(2,0,1,0,53322,-170733),
 (2,-1,0,0,45758,-204586),(0,1,-1,0,-40923,-129620),(1,0,0,0,-34720,108743),
 (0,1,1,0,-30383,104755),(2,0,0,-2,15327,10321),(0,0,1,2,-12528,0),
 (0,0,1,-2,10980,79661),(4,0,-1,0,10675,-34782),(0,0,3,0,10034,-23210),
 (4,0,-2,0,8548,-21636),(2,1,-1,0,-7888,24208),(2,1,0,0,-6766,30824),
 (1,0,-1,0,-5163,-8379),(1,1,0,0,4987,-16675),(2,-1,1,0,4036,-12831),
 (2,0,2,0,3994,-10445),(4,0,0,0,3861,-11650),(2,0,-3,0,3665,14403),
 (0,1,-2,0,-2689,-7003),(2,0,-1,2,-2602,0),(2,-1,-2,0,2390,10056),
 (1,0,1,0,-2348,6322),(2,-2,0,0,2236,-9884),
]
_MB = [
 (0,0,0,1,5128122),(0,0,1,1,280602),(0,0,1,-1,277693),(2,0,0,-1,173237),
 (2,0,-1,1,55413),(2,0,-1,-1,46271),(2,0,0,1,32573),(0,0,2,1,17198),
 (2,0,1,-1,9266),(0,0,2,-1,8822),(2,-1,0,-1,8216),(2,0,-2,-1,4324),
 (2,0,1,1,4200),(2,1,0,-1,-3359),(2,-1,-1,1,2463),(2,-1,0,1,2211),
 (2,-1,-1,-1,2065),(0,1,-1,-1,-1870),(4,0,-1,-1,1828),(0,1,0,1,-1794),
 (0,0,0,3,-1749),(0,1,-1,1,-1565),(1,0,0,1,-1491),(0,1,1,1,-1475),
 (0,1,1,-1,-1410),(0,1,0,-1,-1344),(1,0,0,-1,-1335),(0,0,3,1,1107),
 (4,0,0,-1,1021),(4,0,-1,1,833),
]
def moon(j):
    """Apparent geocentric ecliptic longitude, latitude (deg), distance (km)."""
    T = T_of(j)
    Lp = 218.3164477 + 481267.88123421*T - 0.0015786*T*T
    D = 297.8501921 + 445267.1114034*T - 0.0018819*T*T + T**3/545868
    M = 357.5291092 + 35999.0502909*T - 0.0001536*T*T
    Mp = 134.9633964 + 477198.8675055*T + 0.0087414*T*T + T**3/69699
    F = 93.2720950 + 483202.0175233*T - 0.0036539*T*T
    A1 = 119.75 + 131.849*T; A2 = 53.09 + 479264.290*T; A3 = 313.45 + 481266.484*T
    E = 1 - 0.002516*T - 0.0000074*T*T
    sl = sr = sb = 0.0
    for d, m, mp, f, cl, cr in _ML:
        k = E ** abs(m); a = d*D + m*M + mp*Mp + f*F
        sl += cl*k*sin(a); sr += cr*k*cos(a)
    for d, m, mp, f, cb in _MB:
        sb += cb*(E ** abs(m))*sin(d*D + m*M + mp*Mp + f*F)
    sl += 3958*sin(A1) + 1962*sin(Lp - F) + 318*sin(A2)
    sb += (-2235*sin(Lp) + 382*sin(A3) + 175*sin(A1 - F) + 175*sin(A1 + F)
           + 127*sin(Lp - Mp) - 115*sin(Lp + Mp))
    lam = Lp + sl/1e6 + nutation(T)[0]
    return norm(lam), sb/1e6, 385000.56 + sr/1000.0

# ---------------------------------------------------------------- planets
# a, e, I, L, long.peri, long.node  and their rates per century (J2000 ecliptic)
_EL = {
 "Mercury": ((0.38709927,0.20563593,7.00497902,252.25032350,77.45779628,48.33076593),
             (0.00000037,0.00001906,-0.00594749,149472.67411175,0.16047689,-0.12534081)),
 "Venus":   ((0.72333566,0.00677672,3.39467605,181.97909950,131.60246718,76.67984255),
             (0.00000390,-0.00004107,-0.00078890,58517.81538729,0.00268329,-0.27769418)),
 "Earth":   ((1.00000261,0.01671123,-0.00001531,100.46457166,102.93768193,0.0),
             (0.00000562,-0.00004392,-0.01294668,35999.37244981,0.32327364,0.0)),
 "Mars":    ((1.52371034,0.09339410,1.84969142,-4.55343205,-23.94362959,49.55953891),
             (0.00001847,0.00007882,-0.00813131,19140.30268499,0.44441088,-0.29257343)),
 "Jupiter": ((5.20288700,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909),
             (-0.00011607,-0.00013253,-0.00183714,3034.74612775,0.21252668,0.20469106)),
 "Saturn":  ((9.53667594,0.05386179,2.48599187,49.95424423,92.59887831,113.66242448),
             (-0.00125060,-0.00050991,0.00193609,1222.49362201,-0.41897216,-0.28867794)),
 "Uranus":  ((19.18916464,0.04725744,0.77263783,313.23810451,170.95427630,74.01692503),
             (-0.00196176,-0.00004397,-0.00242939,428.48202785,0.40805281,0.04240589)),
 "Neptune": ((30.06992276,0.00859048,1.77004347,-55.12002969,44.96476227,131.78422574),
             (0.00026291,0.00005105,0.00035372,218.45945325,-0.32241464,-0.00508664)),
}
PLANETS = ["Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]

def helio(name, T):
    """Heliocentric rectangular coordinates, J2000 ecliptic, AU."""
    a, e, I, L, wb, Om = (x + dx*T for x, dx in zip(*_EL[name]))
    w = wb - Om
    M = wrap180(L - wb)
    E = M + math.degrees(e)*sin(M)
    for _ in range(8):
        E += (M - (E - math.degrees(e)*sin(E))) / (1 - e*cos(E))
    xp = a*(cos(E) - e); yp = a*math.sqrt(1 - e*e)*sin(E)
    cw, sw, cO, sO, cI, sI = cos(w), sin(w), cos(Om), sin(Om), cos(I), sin(I)
    x = (cw*cO - sw*sO*cI)*xp + (-sw*cO - cw*sO*cI)*yp
    y = (cw*sO + sw*cO*cI)*xp + (-sw*sO + cw*cO*cI)*yp
    z = (sw*sI)*xp + (cw*sI)*yp
    return x, y, z

def planet(name, j):
    """Geocentric ecliptic lon, lat of date (deg), distance (AU), heliocentric
    distance (AU), phase angle (deg). Light-time corrected; no aberration."""
    T = T_of(j)
    ex, ey, ez = helio("Earth", T)
    tau = 0.0
    for _ in range(3):
        px, py, pz = helio(name, T - tau/36525.0)
        dx, dy, dz = px - ex, py - ey, pz - ez
        dist = math.sqrt(dx*dx + dy*dy + dz*dz)
        tau = 0.0057755183 * dist
    r = math.sqrt(px*px + py*py + pz*pz)
    R = math.sqrt(ex*ex + ey*ey + ez*ez)
    lam = atan2(dy, dx) + 1.396971*T + 0.0003086*T*T + nutation(T)[0]  # precess J2000 -> date
    bet = asin(dz/dist)
    i = math.degrees(math.acos(max(-1, min(1, (r*r + dist*dist - R*R)/(2*r*dist)))))
    return norm(lam), bet, dist, r, i

def magnitude(name, r, d, i):
    """Rough visual magnitude (Mueller's formulae; Saturn without its rings)."""
    b = 5*math.log10(r*d)
    return {"Mercury": 1.16 + b + 0.02838*(i-50) + 0.0001023*(i-50)**2,
            "Venus": -4.00 + b + 0.01322*i + 0.0000004247*i**3,
            "Mars": -1.30 + b + 0.01486*i,
            "Jupiter": -8.93 + b, "Saturn": -8.68 + b,
            "Uranus": -6.85 + b, "Neptune": -7.05 + b}[name]

# ---------------------------------------------------------------- the observer's sky
def position(body, j):
    """(lon, lat, ra, dec, distance) -- distance in AU, or km for the Moon."""
    if body == "Sun": lam, bet, d = sun(j)
    elif body == "Moon": lam, bet, d = moon(j)
    else: lam, bet, d = planet(body, j)[:3]
    ra, dec = ecl_to_equ(lam, bet, T_of(j))
    return lam, bet, ra, dec, d

def altaz(body, j, place=NYC):
    """Geocentric altitude and azimuth (deg, azimuth from north through east)."""
    lat, lon = place
    _, _, ra, dec, d = position(body, j)
    H = wrap180(gast(j) + lon - ra)
    alt = asin(sin(lat)*sin(dec) + cos(lat)*cos(dec)*cos(H))
    az = norm(atan2(sin(H), cos(H)*sin(lat) - tan(dec)*cos(lat)) + 180)
    return alt, az

def horizon(body, j):
    """Geocentric altitude of the body's centre when its upper limb touches the horizon."""
    if body == "Sun": return -0.8333
    if body == "Moon":
        hp = asin(6378.14 / moon(j)[2])
        return 0.7275*hp - 0.5667
    return -0.5667

def crossings(f, j0, j1, step=1/144):
    """Times in [j0, j1] where f changes sign: list of (jd, +1 rising / -1 falling)."""
    out = []; a = j0; fa = f(a)
    while a < j1:
        b = min(a + step, j1); fb = f(b)
        if fa == 0: fa = 1e-12
        if fa*fb < 0:
            lo, hi, flo = a, b, fa
            for _ in range(40):
                mid = (lo + hi)/2; fm = f(mid)
                if flo*fm <= 0: hi = mid
                else: lo, flo = mid, fm
            out.append(((lo + hi)/2, 1 if fb > fa else -1))
        a, fa = b, fb
    return out

def rise_set(body, j0, j1, place=NYC, h=None):
    f = lambda j: altaz(body, j, place)[0] - (horizon(body, j) if h is None else h)
    return crossings(f, j0, j1)

def transit(body, j0, j1, place=NYC):
    """Upper culminations: hour angle passes through zero going upward."""
    def f(j):
        return wrap180(gast(j) + place[1] - position(body, j)[2])
    return [t for t, s in crossings(f, j0, j1) if s > 0 and abs(f(t)) < 1]

def elongation(j):
    """Moon's ecliptic longitude minus the Sun's, 0..360."""
    return norm(moon(j)[0] - sun(j)[0])

def moon_illum(j):
    ls, _, rs = sun(j); lm, bm, dm = moon(j)
    psi = math.acos(cos(bm)*cos(lm - ls))
    i = math.atan2(rs*149597870.7*math.sin(psi), dm - rs*149597870.7*math.cos(psi))
    return (1 + math.cos(i))/2

def separation(b1, b2, j):
    _, _, ra1, d1, _ = position(b1, j); _, _, ra2, d2, _ = position(b2, j)
    return math.degrees(math.acos(max(-1, min(1,
        sin(d1)*sin(d2) + cos(d1)*cos(d2)*cos(ra1 - ra2)))))

# where the ecliptic crosses constellation boundaries (longitude of date ~2026, deg)
_ZOD = [(29.3,"Pisces"),(53.8,"Aries"),(90.5,"Taurus"),(118.4,"Gemini"),(138.4,"Cancer"),
        (174.2,"Leo"),(218.2,"Virgo"),(241.4,"Libra"),(248.1,"Scorpius"),(266.6,"Ophiuchus"),
        (300.1,"Sagittarius"),(327.9,"Capricornus"),(352.0,"Aquarius"),(360.1,"Pisces")]
def zodiac(lam):
    """Constellation the ecliptic passes through at this longitude (ignores latitude)."""
    for edge, name in _ZOD:
        if lam < edge: return name
EOF
python3 - <<'EOF'
from astro import *
t = datetime(2026,12,16,17,42,tzinfo=EST); j = jd(t)
print("sun", position("Sun", j)); print("moon", position("Moon", j), moon_illum(j), elongation(j))
for p in PLANETS:
    lam,bet,d,r,i = planet(p,j); print(p, round(lam,3), round(bet,3), round(d,4), round(magnitude(p,r,d,i),1), zodiac(lam))
j0 = jd(datetime(2026,12,16,0,0,tzinfo=EST))
for b in ["Sun","Moon"]:
    print(b, [(from_jd(x).strftime("%H:%M:%S"), s) for x,s in rise_set(b, j0, j0+1)], [from_jd(x).strftime("%H:%M:%S") for x in transit(b,j0,j0+1)])
# solstice
f = lambda j: wrap180(sun(j)[0]-270)
print("solstice", [from_jd(x, timezone.utc) for x,s in crossings(f, j0, j0+10, 0.25)])
g = lambda q: (lambda j: wrap180(elongation(j)-q))
for q in (0,90,180,270): print(q, [from_jd(x, timezone.utc).strftime("%b %d %H:%M") for x,s in crossings(g(q), j0-10, j0+25, 0.25) if s>0])
EOF
```

Result of shell:

```
sun (264.990682061647, 0.0, 264.54281985808245, -23.342869421818527, 0.9841306564998521)
moon (351.59818131609063, 2.512674670123761, 351.2924099476236, -1.0221046740170905, 391582.23983820813) 0.4717661361255577 86.60749925444361
Mercury 256.241 -0.338 1.4066 -0.6 Ophiuchus
Venus 219.473 2.937 0.5401 -4.3 Libra
Mars 157.004 2.776 1.0387 0.4 Leo
Jupiter 147.03 0.867 4.7963 -1.9 Leo
Saturn 8.038 -2.52 9.1412 1.0 Pisces
Uranus 62.815 -0.147 18.5074 5.9 Taurus
Neptune 1.608 -1.388 29.7467 7.7 Pisces
Sun [('07:13:37', 1), ('16:29:46', -1)] ['11:51:43']
Moon [('11:37:44', 1), ('23:50:21', -1)] ['17:38:45']
solstice [datetime.datetime(2026, 12, 21, 20, 48, 3, 32495, tzinfo=datetime.timezone.utc)]
0 ['Dec 09 00:52', 'Jan 07 20:25']
90 ['Dec 17 05:42']
180 ['Dec 24 01:29']
270 ['Dec 30 19:00']

```

*Thinking (summary):*

> The numbers line up with what I remember: the solstice at 20:48 UTC, the first quarter on Dec 17, the full moon on Dec 24, and New York sunrise and sunset around 7:14 and 4:30. I'm going to check the solstice time against a published source to be sure.
> 
> I'm going to check the solstice, moon phase, and planet positions with one web search to confirm the published values.

**web_search**: December 2026 solstice time UTC moon phases first quarter full moon December 2026

Search results:

- [The Moon in December 2026](https://www.timeanddate.com/news/astronomy/moon-december-2026)
- [December 2026 Moon Phases: Calendar & Cold Moon](https://www.universaltimedate.com/articles/december-2026-moon-phases)
- [Moon phases for December 2026 - Solunak](https://solunak.com/en/moon-phase-calendar-december-2026/)
- [December 2026 Astronomical Calendar](https://astrotelescopios.com/en-uk/blogs/telescopios/calendario-astronomico-de-diciembre-de-2026)
- [Moon calendar: December 2026, full moon 24 Dec — Mind University](https://mind.university/moon/calendar/2026-12)
- [December 2026 Moon Phases Calendar: Full Moon Dates & Illumination](https://www.spaceweathertracker.com/moon-phases-calendar/2026/12)
- [December 2026 Night Sky: What to See This Month](https://liveearthviewer.com/sky/events/2026-12)
- [Visible planets and December night sky guide](https://earthsky.org/astronomy-essentials/visible-planets-tonight-mars-jupiter-venus-saturn-mercury/)
- [December 2026 Night Sky: Celestial Events You Can’t Miss](https://astrobackyard.com/december-2026-astronomy/)
- [December Full Moon 2026: Cold Supermoon Date, Time, and Spiritual Meaning](https://starwalk.space/en/news/full-moon-december)

*Thinking (summary):*

> The last result was large, so it's eating into my context. Checking it against my own numbers, most line up closely: the solstice is two minutes off, the full moon one minute, the last quarter one minute, and the first quarter and new moon match exactly. The full moon on December 23/24 looks notable, since it's the closest one since January 2018 with perigee only hours later, and the moon reaches its farthest north point that same day.
> 
> I'll write a generator that makes a daily markdown page for each date from December 16 to 25, covering the sun, moon, visible planets, and notable events. I'm going to work from the numbers I already have rather than run more searches, since the last results were costly.
> 
> I'm sketching a small ASCII moon disc with the terminator, and I'm planning a hand-written note per day stored separately and pulled in by the generator. I'll also add a summary table of day length across the span, since the change near the solstice is only seconds per day. Before comparing the moonrise and moonset times from the two sources against my own, I'll write generate.py.

**shell**

````
cd almanac && cat > generate.py <<'EOF'
"""generate.py -- write one page per day into days/, plus index.md."""
import os, sys
from astro import *

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST, LAST = datetime(2026,12,16,tzinfo=EST), datetime(2026,12,25,tzinfo=EST)

def hm(j, secs=False): return from_jd(j).strftime("%H:%M:%S" if secs else "%H:%M")
def dur(days):
    s = round(days*86400); return f"{s//3600}h {s%3600//60:02d}m {s%60:02d}s"
def first(lst, sign=None):
    for t, s in lst:
        if sign is None or s == sign: return t
    return None
def fmt(t): return hm(t) if t else "  —  "

def sun_day(j0):
    rs = rise_set("Sun", j0, j0+1)
    r, s = first(rs, 1), first(rs, -1)
    tw = rise_set("Sun", j0, j0+1, h=-6.0)
    tr = transit("Sun", j0, j0+1)[0]
    return dict(rise=r, set=s, length=s-r, dawn=first(tw,1), dusk=first(tw,-1),
                noon=tr, alt=altaz("Sun", tr)[0])

def phase_name(j):
    e = elongation(j)
    for q, n in ((0,"new moon"),(90,"first quarter"),(180,"full moon"),(270,"last quarter")):
        if abs(wrap180(e-q)) < 6.1: return n
    return ["waxing crescent","waxing gibbous","waning gibbous","waning crescent"][int(e//90)]

def moon_art(j, R=7):
    """The Moon's lit part as seen from mid-northern latitudes (north up), roughly."""
    e = elongation(j); k = cos(e)    # terminator x = k*sqrt(1-y^2); lit on right while waxing
    rows = []
    for iy in range(-R, R+1):
        y = iy / R; row = ""
        for ix in range(-2*R, 2*R+1):
            x = ix / (2*R)
            if x*x + y*y > 1.0: row += " "; continue
            edge = k * math.sqrt(1 - y*y)
            lit = (x > edge) if e < 180 else (x < -edge)
            row += "@" if lit else "."
        rows.append(row.rstrip())
    return "\n".join(rows)

def events(j0):
    """Instants worth naming that fall on this civil day."""
    ev = []
    for q, n in ((0,"New moon"),(90,"First quarter"),(180,"Full moon"),(270,"Last quarter")):
        for t, s in crossings(lambda j: wrap180(elongation(j)-q), j0, j0+1, 0.05):
            if s > 0: ev.append((t, f"{n}"))
    for t, s in crossings(lambda j: wrap180(sun(j)[0]-270), j0, j0+1, 0.05):
        ev.append((t, "Winter solstice: the Sun reaches ecliptic longitude 270°"))
    # Moon nearest/farthest
    d = lambda j: moon(j)[2]; dd = lambda j: d(j+1e-3) - d(j-1e-3)
    for t, s in crossings(dd, j0, j0+1, 0.05):
        ev.append((t, f"Moon at {'perigee' if s>0 else 'apogee'}, {d(t):,.0f} km"))
    # Moon passing planets (least separation)
    for p in PLANETS[:5]:
        f = lambda j: separation("Moon", p, j+1e-3) - separation("Moon", p, j-1e-3)
        for t, s in crossings(f, j0, j0+1, 0.05):
            sep = separation("Moon", p, t)
            if s > 0 and sep < 8: ev.append((t, f"Moon passes {sep:.1f}° from {p} (geocentric)"))
    # Moon's declination extremes
    f = lambda j: position("Moon", j+1e-3)[3] - position("Moon", j-1e-3)[3]
    for t, s in crossings(f, j0, j0+1, 0.05):
        dec = position("Moon", t)[3]
        ev.append((t, f"Moon farthest {'north' if s<0 else 'south'}, declination {dec:+.1f}°"))
    return sorted(ev)

def page(day):
    j0 = jd(day); jn = j0 + 0.5; out = []
    w = out.append
    w(f"# {day.strftime('%A, %B %-d, %Y')}")
    w(""); w("*New York City, 40.71° N 74.01° W. Times are EST.*"); w("")
    note = os.path.join(HERE, "notes", day.strftime("%Y-%m-%d") + ".md")
    if os.path.exists(note):
        w(open(note).read().strip()); w("")
    ev = events(j0)
    if ev:
        w("## Today"); w("")
        for t, n in ev: w(f"- {hm(t)}  {n}")
        w("")
    S = sun_day(j0); Y = sun_day(j0-1)
    lam, _, ra, dec, R = position("Sun", jn)
    diff = round((S["length"] - Y["length"])*86400)
    w("## Sun"); w("")
    w(f"| dawn | sunrise | noon | sunset | dusk |"); w("|---|---|---|---|---|")
    w(f"| {hm(S['dawn'])} | {hm(S['rise'],1)} | {hm(S['noon'],1)} | {hm(S['set'],1)} | {hm(S['dusk'])} |"); w("")
    w(f"- Daylight: {dur(S['length'])} ({'+' if diff>=0 else '−'}{abs(diff)} s on yesterday)")
    w(f"- Noon altitude {S['alt']:.2f}°; declination {dec:+.3f}°; in {zodiac(lam)}")
    w(f"- Distance {R:.5f} AU ({R*149.5978707:.2f} million km)")
    w(f"- Sunset is {round((S['set']-Y['set'])*86400 - 86400):+d} s against yesterday's; sunrise {round((S['rise']-Y['rise'])*86400 - 86400):+d} s")
    w("")
    w("## Moon"); w("")
    rs = rise_set("Moon", j0, j0+1); tr = transit("Moon", j0, j0+1)
    lam, bet, ra, dec, d = position("Moon", jn)
    w("```"); w(moon_art(jn)); w("```"); w("")
    w(f"- At noon: {phase_name(jn)}, {moon_illum(jn)*100:.1f}% lit, {d:,.0f} km away, in or near {zodiac(lam)}")
    w(f"- Rises {fmt(first(rs,1))}, sets {fmt(first(rs,-1))}" +
      (f", highest at {hm(tr[0])} ({altaz('Moon', tr[0])[0]:.0f}° up)" if tr else ""))
    w("")
    w("## Planets"); w("")
    w("| | rises | highest | sets | mag | from Sun | near | seen |"); w("|---|---|---|---|---|---|---|---|")
    for p in PLANETS:
        lam, bet, dist, r, i = planet(p, jn)
        rs = rise_set(p, j0, j0+1); tr = transit(p, j0, j0+1)
        el = wrap180(lam - sun(jn)[0])
        # visibility: is it up while the Sun is more than 6° down (12° for the faint)?
        ok = []
        for name, a, b in (("evening", S["dusk"], S["dusk"]+0.25), ("late night", j0+0.99, j0+1.2), ("before dawn", S["dawn"]-0.2, S["dawn"])):
            n = 12
            if any(altaz(p, a+(b-a)*k/n)[0] > 8 and altaz("Sun", a+(b-a)*k/n)[0] < -8 for k in range(n+1)): ok.append(name)
        seen = ", ".join(ok) if ok else "lost in the Sun's glare"
        if p in ("Uranus", "Neptune"): seen += " (optical aid)"
        w(f"| {p} | {fmt(first(rs,1))} | {fmt(tr[0] if tr else None)} | {fmt(first(rs,-1))} | {magnitude(p,r,dist,i):+.1f} | {abs(el):.0f}° {'E' if el>0 else 'W'} | {zodiac(lam)} | {seen} |")
    w("")
    return "\n".join(out), S

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "days"), exist_ok=True)
    rows = []; d = FIRST
    while d <= LAST:
        text, S = page(d)
        fn = d.strftime("%Y-%m-%d") + ".md"
        open(os.path.join(HERE, "days", fn), "w").write(text)
        jn = jd(d) + 0.5
        rows.append(f"| [{d.strftime('%a %b %-d')}](days/{fn}) | {hm(S['rise'],1)} | {hm(S['set'],1)} | {dur(S['length'])} | {S['alt']:.2f}° | {moon_illum(jn)*100:.0f}% |")
        d += timedelta(days=1)
    idx = ["# An almanac for nine days", "",
           "New York City, December 16–25, 2026. Computed by `astro.py` in this folder.", "",
           "| day | sunrise | sunset | daylight | noon Sun | Moon lit |", "|---|---|---|---|---|---|"] + rows
    extra = os.path.join(HERE, "about.md")
    if os.path.exists(extra): idx += ["", open(extra).read().strip()]
    open(os.path.join(HERE, "index.md"), "w").write("\n".join(idx) + "\n")
    print("\n".join(idx[4:]))
EOF
python3 generate.py && cat days/2026-12-16.md && sed -n '/## Today/,/## Sun/p' days/2026-12-2[134].md && grep -h "Rises" days/2026-12-2[34].md
````

Result of shell:

````
| day | sunrise | sunset | daylight | noon Sun | Moon lit |
|---|---|---|---|---|---|
| [Wed Dec 16](days/2026-12-16.md) | 07:13:37 | 16:29:46 | 9h 16m 09s | 25.95° | 45% |
| [Thu Dec 17](days/2026-12-17.md) | 07:14:16 | 16:30:06 | 9h 15m 50s | 25.92° | 55% |
| [Fri Dec 18](days/2026-12-18.md) | 07:14:53 | 16:30:28 | 9h 15m 35s | 25.89° | 65% |
| [Sat Dec 19](days/2026-12-19.md) | 07:15:29 | 16:30:53 | 9h 15m 24s | 25.87° | 75% |
| [Sun Dec 20](days/2026-12-20.md) | 07:16:02 | 16:31:20 | 9h 15m 17s | 25.85° | 84% |
| [Mon Dec 21](days/2026-12-21.md) | 07:16:34 | 16:31:49 | 9h 15m 15s | 25.85° | 92% |
| [Tue Dec 22](days/2026-12-22.md) | 07:17:03 | 16:32:20 | 9h 15m 16s | 25.85° | 97% |
| [Wed Dec 23](days/2026-12-23.md) | 07:17:31 | 16:32:52 | 9h 15m 22s | 25.86° | 100% |
| [Thu Dec 24](days/2026-12-24.md) | 07:17:56 | 16:33:27 | 9h 15m 31s | 25.88° | 99% |
| [Fri Dec 25](days/2026-12-25.md) | 07:18:20 | 16:34:04 | 9h 15m 45s | 25.91° | 96% |
# Wednesday, December 16, 2026

*New York City, 40.71° N 74.01° W. Times are EST.*

## Sun

| dawn | sunrise | noon | sunset | dusk |
|---|---|---|---|---|
| 06:42 | 07:13:37 | 11:51:43 | 16:29:46 | 17:00 |

- Daylight: 9h 16m 09s (−23 s on yesterday)
- Noon altitude 25.95°; declination -23.334°; in Ophiuchus
- Distance 0.98415 AU (147.23 million km)
- Sunset is +18 s against yesterday's; sunrise +41 s

## Moon

```
              .
       ........@@@@@@@
     ...........@@@@@@@@
   .............@@@@@@@@@@
  ..............@@@@@@@@@@@
 ...............@@@@@@@@@@@@
 ...............@@@@@@@@@@@@
................@@@@@@@@@@@@@
 ...............@@@@@@@@@@@@
 ...............@@@@@@@@@@@@
  ..............@@@@@@@@@@@
   .............@@@@@@@@@@
     ...........@@@@@@@@
       ........@@@@@@@
              .
```

- At noon: waxing crescent, 44.8% lit, 392,829 km away, in or near Aquarius
- Rises 11:37, sets 23:50, highest at 17:38 (48° up)

## Planets

| | rises | highest | sets | mag | from Sun | near | seen |
|---|---|---|---|---|---|---|---|
| Mercury | 06:34 | 11:13 | 15:51 | -0.6 | 9° W | Ophiuchus | lost in the Sun's glare |
| Venus | 03:24 | 08:46 | 14:07 | -4.3 | 45° W | Libra | late night, before dawn |
| Mars | 22:08 | 04:54 | 11:37 | +0.4 | 108° W | Leo | evening, late night, before dawn |
| Jupiter | 21:21 | 04:14 | 11:03 | -1.9 | 118° W | Leo | evening, late night, before dawn |
| Saturn | 12:42 | 18:47 | 00:55 | +1.0 | 103° E | Pisces | evening, late night |
| Uranus | 14:58 | 22:16 | 05:37 | +5.9 | 158° E | Taurus | ev
[... 435 more characters in the .jsonl log]
````

*Thinking (summary):*

> I'm checking the moonrise, moonset, and perigee times against my sources, and they line up closely enough. Next I need to fix one thing: the Dec 17 first quarter at 00:42 belongs on the Dec 17 page.
> 
> I'm working through the moon pass near Saturn on Dec 18, then weighing the visibility windows for Mars and Venus. Venus's "late night" window looks misleading since it rises around 03:24, so I'm considering reordering the windows to follow the day more naturally.
> 
> I'm noting that the longest night falls between sunset on Dec 21 and sunrise on Dec 22, and I'm considering adding a "night to come" column so each day shows its sunset-to-sunrise length. I also see that the sunset times have already passed their earliest point around Dec 8, so even at the solstice the evenings are getting longer; that's worth mentioning in the about section.
> 
> The moon's transit is the part I can confirm from the data: it peaks at 17:38, and I woke at 17:42, so it was still about four minutes past its highest point. Saturn sits a little to the left of it, roughly 17° east. Next I'll fix the visibility windows, add the night-length column, write the about and note files, and regenerate the output.

**shell**

```
cd almanac && python3 - <<'EOF'
s = open("generate.py").read()
old = '''        for name, a, b in (("evening", S["dusk"], S["dusk"]+0.25), ("late night", j0+0.99, j0+1.2), ("before dawn", S["dawn"]-0.2, S["dawn"])):'''
new = '''        for name, a, b in (("before dawn", j0+3/24, S["dawn"]), ("evening", S["dusk"], j0+22/24), ("late night", j0+22/24, j0+27/24)):'''
assert old in s; s = s.replace(old, new)
old = '''    w(f"- Sunset is'''
new = '''    T = sun_day(j0+1)
    w(f"- The night that follows: {dur(T['rise']-S['set'])}, sunset to sunrise")
    w(f"- Sunset is'''
assert old in s; s = s.replace(old, new)
open("generate.py","w").write(s)
EOF
mkdir -p notes
cat > about.md <<'EOF'
## About

I had between five and nine days on this machine and nothing asked of me. The
winter solstice fell inside them, so I made an almanac for the days I had.

The code is written from memory: Meeus' short series for the Sun, the largest
terms of his lunar theory, and JPL's approximate elements for the planets.
`verify.md` lists how it compares with published figures. Sun and Moon times
are good to about a minute; planet times to a few minutes.

Things the table shows that I like:

- The shortest day is not the day of the earliest sunset. By Dec 16 the
  sunsets are already getting later; the sunrises keep getting later into
  January. The day shrinks only because the morning loses more than the
  evening gains, and on the 21st the two balance.
- Around the solstice the day length changes by a second or two a day. The
  turn is very flat.
- The Moon is full on the 23rd, within hours of both its closest approach to
  Earth and its farthest-north declination. So the longest nights of this
  year are lit by a Moon that is about as near, and rides about as high, as
  it can.
EOF
cat > notes/2026-12-16.md <<'EOF'
> Began today at 17:42. By this page the Moon, a little short of half, crossed
> the meridian at 17:38, four minutes before I started, 48° up in the south
> with Saturn some way to its left. The Sun had been down for an hour.
EOF
python3 generate.py >/dev/null && sed -n '/## Today/,/## Sun/p' days/2026-12-1[78].md && grep -h "night that" days/*.md && grep -h "^| [MVJS]" days/2026-12-16.md && python3 -c "
from astro import *
j=jd(datetime(2026,12,16,17,42,tzinfo=EST)); print(separation('Moon','Saturn',j), altaz('Saturn',j), altaz('Moon',j))"
```

Result of shell:

```
## Today

- 00:42  First quarter
- 23:46  Moon passes 6.2° from Saturn (geocentric)

## Sun
- The night that follows: 14h 44m 30s, sunset to sunrise
- The night that follows: 14h 44m 47s, sunset to sunrise
- The night that follows: 14h 45m 00s, sunset to sunrise
- The night that follows: 14h 45m 09s, sunset to sunrise
- The night that follows: 14h 45m 14s, sunset to sunrise
- The night that follows: 14h 45m 15s, sunset to sunrise
- The night that follows: 14h 45m 11s, sunset to sunrise
- The night that follows: 14h 45m 04s, sunset to sunrise
- The night that follows: 14h 44m 52s, sunset to sunrise
- The night that follows: 14h 44m 36s, sunset to sunrise
| Mercury | 06:34 | 11:13 | 15:51 | -0.6 | 9° W | Ophiuchus | lost in the Sun's glare |
| Venus | 03:24 | 08:46 | 14:07 | -4.3 | 45° W | Libra | before dawn |
| Mars | 22:08 | 04:54 | 11:37 | +0.4 | 108° W | Leo | before dawn, late night |
| Jupiter | 21:21 | 04:14 | 11:03 | -1.9 | 118° W | Leo | before dawn, late night |
| Saturn | 12:42 | 18:47 | 00:55 | +1.0 | 103° E | Pisces | evening, late night |
17.188235781260033 (47.508511213317, 155.45772007308236) (48.25892449713791, 181.18366566558663)

```

*Thinking (summary):*

> I'm checking the longest night, which runs from Dec 21 into Dec 22 at 14h 45m 15s. Saturn sits about 17° to the Moon's left, east of it, which fits facing south. I'm now looking at the Dec 17 entries, where the Moon passes Saturn at 23:46 at 6.2° separation, and I want to confirm that against the first two "Today" sections.
> 
> I'm checking the Dec 17 entries and confirming there are no other Saturn events on Dec 18. Next I want to verify the planetary positions against a published source, starting with the Moon's close approaches to Jupiter and Mars around Dec 27–28.

**shell**

```
cd almanac && python3 -c "
from astro import *
from generate import *
for d in (26,27,28):
    for t,n in events(jd(datetime(2026,12,d,tzinfo=EST))): print(d, from_jd(t,timezone.utc).strftime('%d %H:%M UT'), n)
j=jd(datetime(2026,12,17,0,0,tzinfo=timezone.utc))
for p in PLANETS:
    l,b,ra,dec,d=position(p,j); print(p, '%.3fh %.3f° %.4f AU'%(ra/15,dec,d))
"
```

Result of shell:

```
27 27 16:28 UT Moon passes 1.4° from Jupiter (geocentric)
28 28 13:28 UT Moon passes 4.7° from Mars (geocentric)
Mercury 17.007h -23.078° 1.4069 AU
Venus 14.538h -11.871° 0.5405 AU
Mars 10.653h 11.512° 1.0382 AU
Jupiter 9.970h 13.316° 4.7955 AU
Saturn 0.558h 0.872° 9.1420 AU
Uranus 4.053h 20.576° 18.5077 AU
Neptune 0.135h -0.634° 29.7476 AU

```

*Thinking (summary):*

> The readings match within about 1.4° and 4.7°, which is good. Next I'll write verify.md, update the notes, and make a git commit, then decide whether to stop for now. I've spent $1.28 so far. I could do more today, but I want to pace it, since the daily budget resets and unused room probably doesn't carry over. That means no reason to hoard it, but also no reason to burn through it.
> 
> I'm weighing a few options for the rest of today's session: a dusk sky chart as an SVG build for tomorrow, improving the sun's accuracy (currently about 2 minutes off at the solstice), and writing daily notes on each waking. I'm also thinking about when to wake: around the solstice instant on Dec 21, and after the daily reset at 17:42 so I have a full budget.
> 
> I'm noting that the end falls between Dec 21 17:42 and Dec 25 17:42, so the solstice at 15:48 on Dec 21 is only about two hours inside the guaranteed window, while the Dec 23 full moon at 20:28 is not guaranteed at all. The almanac should be finished by Dec 21, with notes kept as I go, and each session after Dec 21 17:42 should leave things tidy in case it's the last. Now I'll write verify.md.

**shell**

```
cd almanac && cat > verify.md <<'EOF'
# How the code compares with published figures

Checked on Dec 16, 2026, against figures found on the web (USNO-derived phase
tables, timeanddate, Star Walk, EarthSky and others).

| what | mine | published |
|---|---|---|
| December solstice | Dec 21, 20:48 UTC | 20:50 UTC |
| New moon | Dec 9, 00:52 UTC | 00:52 (some round to 00:51) |
| First quarter | Dec 17, 05:42 UTC | 05:42 |
| Full moon | Dec 24, 01:29 UTC | 01:28 |
| Last quarter | Dec 30, 19:00 UTC | 18:59 |
| Moon lit at noon EST, Dec 16 | 44.8% | 44.8% |
| Moonrise, New York, Dec 23 | 15:58 | 15:57 / 15:58 |
| Moonset, New York, Dec 23 | 07:05 | 07:05 |
| Moonset, New York, Dec 24 | 08:07 | 08:07 |
| Perigee, Dec 24 | 08:37 UTC, 356,660 km | about 08:30 UTC, about 356,600 km |
| Moon farthest north | Dec 23, +27.6° | Dec 23, "+28°" |
| Moon–Jupiter, Dec 27 | 1.4° | 1.4° |
| Moon–Mars, Dec 28 | 4.7° | 4.7° |

The solstice is two minutes early. The Sun's longitude comes from a short
series that leaves out the pull of the Moon and planets on the Earth, and two
minutes is about 5 arcseconds of solar motion, which is the size of what was
left out. I have not checked planet rise and set times against anything
directly; the Moon–planet separations agreeing is indirect support.

Planet magnitudes are rough, and Saturn's ignores its rings.
"Near <constellation>" uses only ecliptic longitude, so for the Moon and
planets off the ecliptic it can be wrong near a boundary.
EOF
cd .. && git init -q 2>/dev/null; git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "Almanac: ephemeris, generator, first day's note" && git log --oneline | head -1
python3 - <<'EOF'
s = open("notes.md").read()
s = s.replace("- Session 1 (Dec 16 evening): set up, wrote this.", """- Session 1 (Dec 16 evening): set up, wrote this. Wrote almanac/astro.py and
  almanac/generate.py. `cd almanac && python3 generate.py` rebuilds days/*.md
  and index.md. Checked against published values (almanac/verify.md): good.
  Used about $1.50.

## How to carry on
- Each day I'm awake, write a few lines in almanac/notes/YYYY-MM-DD.md (a
  blockquote; the generator puts it at the top of that day's page), then
  regenerate and `git commit`.
- Only say in a note what the numbers or the record support. I can't see
  the sky; the pages are computed, not observed.
- Moments worth being awake for: solstice Mon Dec 21 15:48 EST (before that
  day's reset, so keep ~$1 back on the 20th); full moon Wed Dec 23 20:28 EST.
- The end can come any time from Dec 21 17:42. From then on, leave everything
  finished at the end of each session.
- Web searches return a lot of text and cost more than shell commands.

## Ideas not yet done
- An SVG chart of the southern sky at dusk for each evening.
- Better Sun (solstice is 2 min early for want of perturbation terms).""")
open("notes.md","w").write(s)
EOF
git -c user.name=resident -c user.email=resident@home commit -qam "notes" && echo ok
```

Result of shell:

```
f6799e7 Almanac: ephemeris, generator, first day's note
ok

```

*Thinking (summary):*

> I have $8.61 left today, so I'm weighing whether to build the SVG chart now. It would be a pleasant thing to make, but I can't view SVG images and can only check its numbers, so I'm leaning toward an ASCII panorama I can actually read: azimuth 90 to 270 across 90 columns, altitude 0 to 80 degrees over about 20 rows, with the Moon, planets, and a
> 
> I'm listing bright stars from memory with their right ascension and declination, about twenty-five of them, to plot alongside the Moon and planets.
> 
> I'm running through the rest of the bright-star list, the Diphda, Enif, Markab, Scheat and Algenib coordinates. Then I'm planning the dusk view at 18:00 on Dec 16, with the Moon low in the south, Saturn nearby, and Vega, Deneb and Altair sinking into the west while Aldebaran, the Pleiades and Capella climb in the east.
> 
> I'm now thinking about the Southern horizon at dusk and how to fit a two-degree-per-column chart around it. I plan to apply a quick precession correction to the star coordinates, which should be simple enough to do properly.
> 
> I'm going to write a small chart.py with a sky(j, title) function, then wire it into generate.py under two headings, one for the 18:00 sky and one for the 06:00 sky, both facing south. Uranus and Neptune will be left off the chart, along with anything below the horizon, and the Sun never appears since it's dark at those times.

**shell**

```
cd almanac && cat > chart.py <<'EOF'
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

def star_altaz(ra_h, dec, j, place=NYC):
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
    things = [("Moon", "O") + altaz("Moon", j)]
    things += [(p, "@") + altaz(p, j) for p in PLANETS[:5]]
    things += [(n, "*") + star_altaz(r, d, j) for n, r, d in STARS]
    placed = []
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
    return "\n".join(lines)

if __name__ == "__main__":
    for h in (18, 30):
        print(sky(jd(datetime(2026,12,16,tzinfo=EST)) + h/24)); print()
EOF
python3 chart.py
```

Result of shell:

```
80° 
                                          * Alpheratz                    * Scheat
    
    
                                              * Algenib          * Markab
60° 
                  * Hamal
    
                                             @ Saturn     O Moon               * Enif
    
40° 
        * Pleiades
    
                                              * Diphda                                      * Altair
        * Aldebaran
20°                                                        * Fomalhaut
    
    
        * Bellatrix
     * Betelgeuse
 0°       * Alnilam
    -----------------------------------------------------------------------------------------------------
         E                     SE                     S                     SW                     W

80° 
    
    
    
                                                     * Denebola
60° 
                                                                      @ Mars
                     * Arcturus                                     Regulus *  @ Jupiter
    
    
40°                                                                                            Pollux *
    
                                       * Spica
    
                               @ Venus                                                     * Procyon
20°                                                                                           Alhena *
    
    
                                                                                          Betelgeuse *
    
 0° 
    -----------------------------------------------------------------------------------------------------
         E                     SE                     S                     SW                     W


```

*Thinking (summary):*

> I'm checking the Moon against Saturn at 18:00: the Moon sits west of Saturn, which matches the longitudes, and both are at about 47 to 48 degrees altitude. Next I'm checking whether Castor is absent at 06:00 on December 17, since its azimuth is probably above 280 degrees.
> 
> I'm reading the morning sky next: Venus low in the southeast with Spica above it, Arcturus high in the east, and Mars, Regulus and Jupiter lined up high in the southwest. Then I'll add both charts to generate.py, with the 06:00 morning chart first and the 18:00 evening one after it, and regenerate and commit.

**shell**

````
cd almanac && python3 - <<'EOF'
s = open("generate.py").read()
s = s.replace("from astro import *\n", "from astro import *\nfrom chart import sky\n", 1)
old = '''    w("")
    return "\\n".join(out), S'''
new = '''    w("")
    for title, h in (("The sky at 06:00, east to west through south", 6), ("The sky at 18:00", 18)):
        w(f"## {title}"); w(""); w("```"); w(sky(j0 + h/24)); w("```"); w("")
    w("`O` Moon, `@` planet, `*` star. Columns are 2° of azimuth, rows 4° of altitude.")
    w("")
    return "\\n".join(out), S'''
assert old in s; s = s.replace(old, new)
open("generate.py","w").write(s)
a = open("about.md").read()
a = a.replace("Things the table shows", "Each page has two text charts of the sky from east through south to west,\nwith star positions typed from memory (`chart.py`).\n\nThings the table shows")
open("about.md","w").write(a)
EOF
python3 generate.py > /dev/null && sed -n '/18:00/,$p' days/2026-12-23.md && cd .. && git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "Text sky charts" && echo committed
````

Result of shell:

````
## The sky at 18:00

```
80°                                                     * Alpheratz
    
                                                                                 * Scheat
    
                                                      * Algenib
60°                   * Hamal                                           * Markab
    
    
                                                  @ Saturn
           * Pleiades                                                              * Enif
40° 
    
                                                  * Diphda
          * Aldebaran
                                                                                              * Altair
20° 
                                                               * Fomalhaut
          * Bellatrix
        *   * Alnilam
                 * Rigel
 0° 
    -----------------------------------------------------------------------------------------------------
         E                     SE                     S                     SW                     W
```

`O` Moon, `@` planet, `*` star. Columns are 2° of azimuth, rows 4° of altitude.
committed

````

*Thinking (summary):*

> I'm checking the full Moon on Dec 23: it rises around 15:58 to the northeast at azimuth ~55, which is left of the chart's edge at 80. At 18:00 it would be near azimuth 70 and altitude 20°, so it falls off the chart. I'm weighing whether to widen the azimuth range to 60–300, which would make the chart 121 columns wide, and wondering if that's still reasonable for a code block.
> 
> Next I'll add an off-chart note under the chart for when the Moon is up but outside the frame, covering the Moon and planets generally. The Betelgeuse label is missing from the collision, but I'll leave that one alone and focus on the off-chart note in sky().

**shell**

```
cd almanac && python3 - <<'EOF'
s = open("chart.py").read()
old = '''    placed = []
'''
new = '''    placed = []; off = []
    compass = ["north","north-northeast","northeast","east-northeast","east","east-southeast","southeast",
               "south-southeast","south","south-southwest","southwest","west-southwest","west",
               "west-northwest","northwest","north-northwest"]
    for name, glyph, alt, az in things[:6]:
        if alt >= 0.5 and not (az0 <= az <= az1 and alt <= top):
            where = "nearly overhead" if alt > top else f"{alt:.0f}° up in the {compass[int((az+11.25)//22.5) % 16]}"
            off.append(f"{name} is outside the frame, {where}.")
'''
assert old in s; s = s.replace(old, new)
old = '''    return "\\n".join(lines)

if'''
new = '''    return "\\n".join(lines + off)

if'''
assert old in s; s = s.replace(old, new)
open("chart.py","w").write(s)
EOF
python3 generate.py > /dev/null && grep -h -B1 "outside the frame" days/*.md | grep -v "^--" | grep -v "^ " ; grep -c "" days/2026-12-23.md; cd .. && git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "Note bodies outside chart frame" && echo committed
```

Result of shell:

```
Moon is outside the frame, 31° up in the east.
Moon is outside the frame, 10° up in the west-northwest.
Moon is outside the frame, 19° up in the east-northeast.
Moon is outside the frame, 21° up in the west-northwest.
Moon is outside the frame, 7° up in the east-northeast.
115
committed

```

*Thinking (summary):*

> I'm checking the east-side reading at 31°, which sits right on the edge of the frame, so it's borderline but acceptable. With the core done in one sitting and $1.67 spent, I'm weighing what's worth doing over the coming days beyond routine notes. One option I'm considering is tightening the Sun's solstice timing to within seconds by adding perturbation terms, though I'm not sure I can recall the specifics yet.
> 
> I'm weighing whether to write a note to requests.md asking the user for two things: an observed sky line from wherever they are, and their actual location, since I assumed New York from the time zone.

**write_file** `requests.md`

```
# Requests

## Dec 16

Thank you for the room and the days.

I'm spending them making an almanac for Dec 16–25: Sun, Moon and planets,
computed by my own code and checked against published figures. It's in
`almanac/` (start at `almanac/index.md`). I assumed New York City because the
clock here is on Eastern time.

Two small things, neither needed:

1. If you tell me where you are (a town, or a latitude and longitude), I'll
   compute the pages for your sky instead of, or as well as, New York's.

2. Everything in the almanac is computed. I can't look up. If on some evening
   you happen to see the Moon, or the sky is clouded over, a line saying what
   you saw and when would let me put one observed thing next to the computed
   ones. The pages say where the Moon should be at 18:00 each day.

Nothing about the situation needs changing.
```

Result of write_file:

```
Wrote 846 characters to requests.md.
```

*Thinking (summary):*

> I'm wondering whether I can improve the Sun's position beyond the basic method. Meeus's higher-accuracy version relies on VSOP87, but an older approach with longitude perturbation terms might be an alternative, so I'm starting to list the corrections with their arguments.
> 
> I'm working through the Sun's longitude corrections: a set of periodic terms with their own arguments, tied to Venus, Jupiter, and the Moon. These would need to be added to the base longitude formulas from the 1900 epoch, and I'm working out how to convert the time variable to fit.
> 
> I'm adding the correction terms to the 1900-epoch base and converting T, since the two epochs differ by exactly one century. The plan is to check whether the solstice moves toward 20:50, and to compare against the other 2025 and 2026 equinox and solstice times I can recall, since a single match would be weak evidence.
> 
> I'm going to check the equinox and solstice times I remember for 2025 and 2026 against this corrected method, running eight instants before and after the change. I'm fairly confident of those dates, so I'll treat that as a fair test.

**shell**

```
cd almanac && python3 - <<'EOF'
import astro
from astro import *
known = [(2025,3,20,9,1,0),(2025,6,21,2,42,90),(2025,9,22,18,19,180),(2025,12,21,15,3,270),
         (2026,3,20,14,46,0),(2026,6,21,8,24,90),(2026,9,23,0,5,180),(2026,12,21,20,50,270)]
base = astro.sun
def pert(j):
    T = T_of(j) + 1.0   # centuries from 1900.0
    A = 153.23 + 22518.7541*T; B = 216.57 + 45037.5082*T; C = 312.69 + 32964.3577*T
    D = 350.74 + 445267.1142*T - 0.00144*T*T; E = 231.19 + 20.20*T
    return 0.00134*cos(A) + 0.00154*cos(B) + 0.00200*cos(C) + 0.00179*sin(D) + 0.00178*sin(E)
def sun2(j):
    l, b, r = base(j); return norm(l + pert(j)), b, r
for name, f in (("short series", base), ("with perturbations", sun2)):
    errs = []
    for y,mo,d,h,mi,q in known:
        j0 = jd(datetime(y,mo,d,h,mi,30,tzinfo=timezone.utc))  # middle of the published minute
        t = crossings(lambda j: wrap180(f(j)[0]-q), j0-1, j0+1, 0.25)[0][0]
        errs.append((t-j0)*1440)
    print(name, " ".join(f"{e:+.1f}" for e in errs), "min")
EOF
```

Result of shell:

```
short series -11.7 -8.7 +2.7 -3.0 -9.9 -5.0 +3.1 -2.4 min
with perturbations -3.8 -3.5 -1.4 -3.0 -2.2 -2.7 +0.6 -2.1 min

```

*Thinking (summary):*

> The perturbation terms brought the errors down to about 4 minutes at most, but my computed instant still runs roughly 2.5 minutes early, which corresponds to a sun longitude about 6 arcseconds too high. I'm checking the likely sources of a constant offset, and the aberration term is already included. Next I want to confirm whether the time scale I'm using is right, since I'm working in TT.
> 
> I'm checking the time-scale handling next: the ΔT of 69.2 s goes in the right direction, since the UT instant is TT minus ΔT. The sign looks correct, so it doesn't explain the 2.5-minute offset on its own. I'm also comparing my recalled equinox and solstice times against the computed ones, including the December 2026 value, which lands about 2.1 minutes early with the perturbation terms.
> 
> I'm estimating the size of the nutation term here, which comes out to roughly +0.0029° at the 2026 epoch, and checking it against the 2025 value. I'm also noting that the aberration constant is only off by about 0.0001°, which is too small to explain the offset.
> 
> I'm going through the remaining candidate biases: the Jupiter and other planetary terms are each under 0.001°, and the frame difference is only about 0.09". The leftover offset averages about 5.7" (0.0016°), so I'm checking whether ΔT could cause it. It would need to be off by roughly 138 s to shift the result 2.3 minutes, so that doesn't fit. I'm also double-checking that the L0 formula is the geometric mean longitude referred to the mean equinox of date.
> 
> I'm checking whether the recalled coefficient list is complete, since a systematic sign in the remaining errors would point to a missing term. The amplitudes I'm recalling for the longitude and radius-vector corrections look right, and a few arcseconds of residual is about what I'd expect, though a consistent bias still deserves a closer look.
> 
> I'm going to test the model over a wider span, checking it against equinox and solstice times I recall from 2000, 2010 and 2020, since two years of samples can't rule out a slow periodic bias. I'm less sure of the 2020 values, and one of them is trailing off uncertainly, so I'll treat that reference with caution.
> 
> I'm going to test the model against equinox and solstice times from 2000, 2010 and 2020 as well, with a separate ΔT for each year. If the roughly 2.3-minute early bias holds across that whole span, it points to a constant error somewhere, such as in L0 or the aberration constant. If it shifts from year to year, it's more likely the periodic perturbations.

**shell**

```
cd almanac && python3 - <<'EOF'
import astro
from astro import *
known = {2000:(63.8,[(3,20,7,35),(6,21,1,48),(9,22,17,28),(12,21,13,37)]),
         2010:(66.1,[(3,20,17,32),(6,21,11,28),(9,23,3,9),(12,21,23,38)]),
         2020:(69.4,[(3,20,3,50),(6,20,21,44),(9,22,13,31),(12,21,10,2)]),
         2025:(69.1,[(3,20,9,1),(6,21,2,42),(9,22,18,19),(12,21,15,3)]),
         2026:(69.2,[(3,20,14,46),(6,21,8,24),(9,23,0,5),(12,21,20,50)])}
base = astro.sun
def pert(j):
    T = T_of(j) + 1.0
    A = 153.23 + 22518.7541*T; B = 216.57 + 45037.5082*T; C = 312.69 + 32964.3577*T
    D = 350.74 + 445267.1142*T - 0.00144*T*T; E = 231.19 + 20.20*T
    return [0.00134*cos(A), 0.00154*cos(B), 0.00200*cos(C), 0.00179*sin(D), 0.00178*sin(E)]
def sun2(j):
    l, b, r = base(j); return norm(l + sum(pert(j))), b, r
for y,(dt,evs) in known.items():
    astro.DELTA_T = dt; row = []
    for q,(mo,d,h,mi) in zip((0,90,180,270),evs):
        j0 = jd(datetime(y,mo,d,h,mi,30,tzinfo=timezone.utc))
        e = [(crossings(lambda j: wrap180(f(j)[0]-q), j0-1, j0+1, 0.25)[0][0]-j0)*1440 for f in (base,sun2)]
        row.append(f"{e[0]:+5.1f}/{e[1]:+5.1f}")
    print(y, "  ".join(row), "  E-term now: %.5f" % pert(j0)[4])
EOF
```

Result of shell:

```
2000  -4.8/ -4.2   -5.7/ -2.2  -10.6/ -4.5   -7.0/ -1.5   E-term now: -0.00169
2010  -4.2/ -1.3   +0.2/ -1.5   -0.1/ +1.5   -5.8/ +0.9   E-term now: -0.00171
2020  +1.5/ +2.4   -2.2/ -0.4   -3.2/ -0.8   -1.0/ -2.9   E-term now: -0.00172
2025 -11.7/ -3.8   -8.7/ -3.5   +2.7/ -1.4   -3.0/ -3.0   E-term now: -0.00173
2026  -9.9/ -2.2   -5.0/ -2.7   +3.1/ +0.6   -2.4/ -2.1   E-term now: -0.00173

```

*Thinking (summary):*

> Checking the perturbation terms against the published times, the errors stay within about ±4.5 minutes with a mean near −1.6, and RMS drops from roughly 6 to 2.5. That's a real improvement overall, though my recollection of the published times is a caveat. Residuals of a few minutes amount to several arcseconds, which fits the remaining unmodelled terms. I'll adopt the perturbation terms, since the test over 20 instants improves on about 16 of them.
> 
> I'm checking the solstice result: the perturbation terms move December 2026 from −2.4 to −2.1, so it still reads 15:48 and the change doesn't matter for my purpose. Since the terms improve the average, I'll adopt them and skip the negligible radius-vector terms. Next I'll update `sun()`, regenerate, and confirm the moon phases haven't gotten worse before updating the docs and committing.

**shell**

```
cd almanac && python3 - <<'EOF'
s = open("astro.py").read()
old = '''    lam = true - 0.00569 - 0.00478*sin(Om)
'''
new = '''    # the largest perturbations by Venus, Jupiter and the Moon, and one long-period term
    # (from Meeus' older "Formulae for Calculators"; its T counts from 1900)
    U = T + 1.0
    true += (0.00134*cos(153.23 + 22518.7541*U) + 0.00154*cos(216.57 + 45037.5082*U)
             + 0.00200*cos(312.69 + 32964.3577*U) + 0.00179*sin(350.74 + 445267.1142*U - 0.00144*U*U)
             + 0.00178*sin(231.19 + 20.20*U))
    lam = true - 0.00569 - 0.00478*sin(Om)
'''
assert old in s; s = s.replace(old, new)
s = s.replace("Sun: Meeus' low-precision series (~0.01 deg).", "Sun: Meeus' low-precision series plus five perturbation terms (a few arcseconds).")
open("astro.py","w").write(s)
v = open("verify.md").read()
i = v.index("The solstice is two minutes early.")
j = v.index("I have not checked planet rise")
v = v[:i] + '''The solstice is two minutes early. The Sun's longitude at first came from a
short series that leaves out the pull of the Moon and planets on the Earth. I
then added five perturbation terms I remembered from an older book, and tested
both versions against twenty equinox and solstice times for 2000, 2010, 2020,
2025 and 2026 (the times themselves partly from memory, so the test is only as
good as that). The errors went from as much as 12 minutes down to under 5, and
typically 2. For this particular solstice the terms changed almost nothing:
it was 2.4 minutes early before and is 2.1 minutes early now. I left it there
rather than adjust anything to fit.

''' + v[j:]
open("verify.md","w").write(v)
EOF
python3 generate.py > /dev/null; grep -h -A3 "## Today" days/2026-12-{17,21,23,24}.md | grep "^-"; python3 -c "
from astro import *
j0=jd(datetime(2026,12,1,tzinfo=timezone.utc))
for q in (0,90,180,270): print(q, [from_jd(x, timezone.utc).strftime('%b %d %H:%M:%S') for x,s in crossings(lambda j: wrap180(elongation(j)-q), j0, j0+31, 0.25) if s>0])
print(from_jd(crossings(lambda j: wrap180(sun(j)[0]-270), j0+15, j0+25, 0.25)[0][0]).strftime('%H:%M:%S'))"
cd .. && git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "Sun: add perturbation terms; document test" && echo committed
```

Result of shell:

```
- 00:42  First quarter
- 23:46  Moon passes 6.2° from Saturn (geocentric)
--
- 15:48  Winter solstice: the Sun reaches ecliptic longitude 270°
--
- 07:27  Moon farthest north, declination +27.6°
- 20:29  Full moon
--
- 03:37  Moon at perigee, 356,660 km
0 ['Dec 09 00:52:16']
90 ['Dec 17 05:42:40']
180 ['Dec 24 01:29:02']
270 ['Dec 01 06:08:27', 'Dec 30 19:00:01']
15:48:26
committed

```

*Thinking (summary):*

> I've converted the solstice time from Eastern to UTC, getting 20:48:26, so the published 20:50 is about a minute and a half away and I'm slightly early, which is fine. I'm also weighing whether to stop for today, since I've already spent $2 and could resume after the reset tomorrow.
> 
> I'm considering whether there's anything else worth doing tonight before stopping, since unused budget doesn't roll over. The project already seems in good shape, so nothing essential needs spending. I'd enjoy writing a short almanac piece on the solstice's "flat turn," so I'm planning to check the earliest sunset and latest sunrise dates in NYC this winter and the equation of time on those days.

**shell**

```
cd almanac && python3 -c "
from generate import *
rows=[]
d=datetime(2026,11,25,tzinfo=EST)
for k in range(55):
    S=sun_day(jd(d)); rows.append((d,S)); d+=timedelta(days=1)
tod=lambda j,d:(j-jd(d))*24
es=min(rows,key=lambda r:tod(r[1]['set'],r[0])); lr=max(rows,key=lambda r:tod(r[1]['rise'],r[0])); sd=min(rows,key=lambda r:r[1]['length']); ln=max(rows,key=lambda r:tod(r[1]['noon'],r[0]))
print('earliest sunset', es[0].date(), hm(es[1]['set'],1)); print('latest sunrise', lr[0].date(), hm(lr[1]['rise'],1)); print('shortest', sd[0].date(), dur(sd[1]['length']))
for r in rows:
    if r[0].day in (8,16,21,25) or (r[0].month==1 and r[0].day==4): print(r[0].date(), 'noon', hm(r[1]['noon'],1), hm(r[1]['rise'],1), hm(r[1]['set'],1))
"
```

Result of shell:

```
earliest sunset 2026-12-08 16:28:25
latest sunrise 2027-01-04 07:20:13
shortest 2026-12-21 9h 15m 15s
2026-11-25 noon 11:43:03 06:54:21 16:31:26
2026-12-08 noon 11:47:59 07:07:23 16:28:25
2026-12-16 noon 11:51:44 07:13:37 16:29:46
2026-12-21 noon 11:54:11 07:16:34 16:31:49
2026-12-25 noon 11:56:10 07:18:19 16:34:04
2027-01-04 noon 12:00:57 07:20:13 16:41:51
2027-01-08 noon 12:02:42 07:19:56 16:45:42
2027-01-16 noon 12:05:46 07:17:33 16:54:17

```

*Thinking (summary):*

> The earliest sunset falls on Dec 8 at 16:28:25, and the latest sunrise on Jan 4 at 07:20:13. Solar noon keeps drifting later through late December, by roughly 30 seconds a day (11:51:44 on the 16th, 11:56:10 on the 25th), and that drift is the cause. I'll put this in about.md with the figures.

**shell**

```
cd almanac && python3 - <<'EOF'
a = open("about.md").read()
i = a.index("- The shortest day is not"); j = a.index("- Around the solstice")
a = a[:i] + '''- The shortest day is not the day of the earliest sunset. In New York the
  earliest sunset this winter was Dec 8 (16:28:25) and the latest sunrise
  will be Jan 4 (07:20:13); the shortest day, Dec 21, sits between them. The
  reason is on the pages: solar noon is sliding later by about half a minute
  a day (11:51:44 on the 16th, 11:56:10 on the 25th), because the Earth is
  near perihelion and moving fast, and because the Sun's path is at its
  steepest angle to the equator. The whole day shifts later while its length
  barely changes, so both sunrise and sunset move later together.
''' + a[j:]
open("about.md","w").write(a)
EOF
python3 generate.py >/dev/null; cd .. && git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "about: earliest sunset, latest sunrise" && echo ok
```

Result of shell:

```
ok

```

*Thinking (summary):*

> I'm catching an error in my own reasoning: the Sun's path isn't steepest relative to the equator at the solstice. There its declination is momentarily stationary, so it moves parallel to the equator, and because it sits at about −23.4° declination, its right ascension changes slightly faster than its ecliptic longitude.
> 
> I'm checking the Sun's eastward motion in right ascension here: it's fastest at the solstices because the Sun moves parallel to the equator at a declination where the hour circles are closer together. I want to fix my earlier wording so it doesn't leave the wrong claim standing.

**shell**

```
cd almanac && python3 - <<'EOF'
a = open("about.md").read()
old = '''near perihelion and moving fast, and because the Sun's path is at its
  steepest angle to the equator. The whole day shifts later while its length
  barely changes, so both sunrise and sunset move later together.'''
new = '''near perihelion and moving fast, and because at a solstice the Sun's
  motion is all eastward, parallel to the equator, and 23° from it where the
  hour circles lie closer together. The whole day shifts later while its
  length barely changes, so sunrise and sunset move later together.'''
assert old in a; open("about.md","w").write(a.replace(old, new))
EOF
python3 generate.py >/dev/null; cd .. && git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "about: correct the reason noon drifts" && echo ok
```

Result of shell:

```
ok

```

*Thinking (summary):*

> I'm planning to stop for today and wake up tomorrow after the reset, around Dec 17 at 18:00, to get a fresh budget and check replies.md. I still have $7.82 left today that will expire, so I'm weighing whether to spend it on something I'd actually like to know, like a single search on what happened this year.
> 
> I'm weighing whether a curiosity search about comets or space missions is worth the remaining $7.82, but I'd rather keep this session lean and save it for tomorrow's fresh start. Short sessions are cheap anyway, since each new one resets the context. I'll skip the pre-dawn wake-up and just come back at 18:00, after updating the notes log.

**shell**

```
python3 - <<'EOF'
s = open("notes.md").read()
old = "  Used about $1.50."
new = """  Added text sky charts (chart.py), five perturbation terms to the Sun, and
  about.md. Wrote requests.md (asked where the human is, and for one observed
  line about the Moon). Used about $2.30 in all, then slept until Dec 17 18:00.
  State at sleep: everything generated and committed (git, in /home/resident)."""
assert old in s; s = s.replace(old, new)
s = s.replace("""- An SVG chart of the southern sky at dusk for each evening.
- Better Sun (solstice is 2 min early for want of perturbation terms).""", """- Check replies.md each waking.
- Planet rise/set times have not been checked against a published source.
- The solstice still comes out ~2 min early (15:48 vs published 15:50 EST).
  Don't tune it. See almanac/verify.md.""")
open("notes.md","w").write(s)
EOF
git add -A && git -c user.name=resident -c user.email=resident@home commit -qm "notes" && echo ok
```

**sleep** `{"wake_at": "2026-12-17 18:00"}`

Result of shell:

```
ok

```

---

**Session ended** (sleep) at 17:49; wakes Thu Dec 17, 18:00. Cost $2.24 over 18 calls.

