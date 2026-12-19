"""astro.py -- a small ephemeris written from memory, for one place and nine days.

Sun: Meeus' low-precision series plus five perturbation terms (a few arcseconds).
Moon: the ELP-2000/82 truncation in Meeus ch. 47 (120 periodic terms plus additives).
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
NYC = (40.7128, -74.0060)          # latitude, east longitude
JERSEY_CITY = (40.7178, -74.0431)  # City Hall; the one place this sky has been looked at from
PLACE, PLACE_NAME = JERSEY_CITY, "Jersey City, New Jersey"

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
    # the largest perturbations by Venus, Jupiter and the Moon, and one long-period term
    # (from Meeus' older "Formulae for Calculators"; its T counts from 1900)
    U = T + 1.0
    true += (0.00134*cos(153.23 + 22518.7541*U) + 0.00154*cos(216.57 + 45037.5082*U)
             + 0.00200*cos(312.69 + 32964.3577*U) + 0.00179*sin(350.74 + 445267.1142*U - 0.00144*U*U)
             + 0.00178*sin(231.19 + 20.20*U))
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
# The smaller terms, added Dec 17 when the Moon turned out to be heading for the Pleiades.
_ML += [
 (0,1,2,0,-2120,5751),(0,2,0,0,-2069,0),(2,-2,-1,0,2048,-4950),(2,0,1,-2,-1773,4130),
 (2,0,0,2,-1595,0),(4,-1,-1,0,1215,-3958),(0,0,2,2,-1110,0),(3,0,-1,0,-892,3258),
 (2,1,1,0,-810,2616),(4,-1,-2,0,759,-1897),(0,2,-1,0,-713,-2117),(2,2,-1,0,-700,2354),
 (2,1,-2,0,691,0),(2,-1,0,-2,596,0),(4,0,1,0,549,-1423),(0,0,4,0,537,-1117),
 (4,-1,0,0,520,-1571),(1,0,-2,0,-487,-1739),(2,1,0,-2,-399,0),(0,0,2,-2,-381,-4421),
 (1,1,1,0,351,0),(3,0,-2,0,-340,0),(4,0,-3,0,330,0),(2,-1,2,0,327,0),
 (0,2,1,0,-323,1165),(1,1,-1,0,299,0),(2,0,3,0,294,0),(2,0,-1,-2,0,8752),
]
_MB += [
 (0,0,1,-3,777),(4,0,-2,1,671),(2,0,0,-3,607),(2,0,2,-1,596),(2,-1,1,-1,491),
 (2,0,-2,1,-451),(0,0,3,-1,439),(2,0,2,1,422),(2,0,-3,-1,421),(2,1,-1,1,-366),
 (2,1,0,1,-351),(4,0,0,1,331),(2,-1,1,1,315),(2,-2,0,-1,302),(0,0,1,3,-283),
 (2,1,1,-1,-229),(1,1,0,-1,223),(1,1,0,1,223),(0,1,-2,-1,-220),(2,1,-1,-1,-220),
 (1,0,1,1,-185),(2,-1,-2,-1,181),(0,1,2,1,-177),(4,0,-2,-1,176),(4,-1,-1,-1,166),
 (1,0,1,-1,-164),(4,0,1,-1,132),(1,0,-1,-1,-119),(4,-1,0,-1,115),(2,-2,0,1,107),
]
N_SHORT = (32, 30)   # how many terms the first two days' pages were made with
def moon(j):
    """Apparent geocentric ecliptic longitude, latitude (deg), distance (km)."""
    T = T_of(j)
    # Mean elements in full. The T^3 and T^4 terms are nothing in 2026 (under 0.001");
    # in 283 BC they are worth 94" in the Moon's longitude. I had left most of them
    # out until old_check.py showed eclipses of 200 BC arriving four minutes early.
    Lp = 218.3164477 + 481267.88123421*T - 0.0015786*T*T + T**3/538841 - T**4/65194000
    D = 297.8501921 + 445267.1114034*T - 0.0018819*T*T + T**3/545868 - T**4/113065000
    M = 357.5291092 + 35999.0502909*T - 0.0001536*T*T + T**3/24490000
    Mp = 134.9633964 + 477198.8675055*T + 0.0087414*T*T + T**3/69699 - T**4/14712000
    F = 93.2720950 + 483202.0175233*T - 0.0036539*T*T - T**3/3526000 + T**4/863310000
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

def altaz(body, j, place=PLACE):
    """Geocentric altitude and azimuth (deg, azimuth from north through east)."""
    lat, lon = place
    _, _, ra, dec, d = position(body, j)
    H = wrap180(gast(j) + lon - ra)
    alt = asin(sin(lat)*sin(dec) + cos(lat)*cos(dec)*cos(H))
    az = norm(atan2(sin(H), cos(H)*sin(lat) - tan(dec)*cos(lat)) + 180)
    return alt, az

def seen_altaz(body, j, place=PLACE):
    """Altitude and azimuth from the ground: the Moon sits lower by its parallax
    (up to a degree). No refraction. Other bodies are unchanged."""
    alt, az = altaz(body, j, place)
    if body == "Moon":
        alt -= asin(6378.14 / moon(j)[2]) * cos(alt)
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

def rise_set(body, j0, j1, place=PLACE, h=None):
    f = lambda j: altaz(body, j, place)[0] - (horizon(body, j) if h is None else h)
    return crossings(f, j0, j1)

def transit(body, j0, j1, place=PLACE):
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
