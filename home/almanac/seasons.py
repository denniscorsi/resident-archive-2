"""seasons.py -- equinoxes and solstices by a second, separate method.

astro.sun() finds the solstice by following the Sun's longitude to 270 deg, and
is about two minutes early for December 2026. This is the other way I know:
Meeus' mean-instant polynomials (years 1000-3000) plus his table of 24
periodic terms. From memory, like the rest. It shares nothing with astro.sun()
except DELTA_T and the hand that typed it.
"""
from math import cos, radians
from astro import DELTA_T, from_jd
from datetime import timezone

MEAN = {  # JDE0 = a + b Y + c Y^2 + d Y^3 + e Y^4,  Y = (year - 2000)/1000
 "March equinox":      (2451623.80984, 365242.37404,  0.05169, -0.00411, -0.00057),
 "June solstice":      (2451716.56767, 365241.62603,  0.00325,  0.00888, -0.00030),
 "September equinox":  (2451810.21715, 365242.01767, -0.11575,  0.00337,  0.00078),
 "December solstice":  (2451900.05952, 365242.74049, -0.06223, -0.00823,  0.00032),
}
TERMS = [
 (485,324.96,1934.136),(203,337.23,32964.467),(199,342.08,20.186),(182,27.85,445267.112),
 (156,73.14,45036.886),(136,171.52,22518.443),(77,222.54,65928.934),(74,296.72,3034.906),
 (70,243.58,9037.513),(58,119.81,33718.147),(52,297.17,150.678),(50,21.02,2281.226),
 (45,247.54,29929.562),(44,325.15,31555.956),(29,60.93,4443.417),(18,155.12,67555.328),
 (17,288.79,4562.452),(16,198.04,62894.029),(14,199.76,31436.921),(12,95.39,14577.848),
 (12,287.11,31931.756),(12,320.81,34777.259),(9,227.73,1222.114),(8,15.45,16859.074),
]

def season(year, which):
    """Julian Ephemeris Day (TT) of the event."""
    Y = (year - 2000)/1000.0
    a, b, c, d, e = MEAN[which]
    j0 = a + b*Y + c*Y*Y + d*Y**3 + e*Y**4
    T = (j0 - 2451545.0)/36525.0
    W = radians(35999.373*T - 2.47)
    dl = 1 + 0.0334*cos(W) + 0.0007*cos(2*W)
    S = sum(A*cos(radians(B + C*T)) for A, B, C in TERMS)
    return j0 + 0.00001*S/dl

def december_solstice(year=2026):
    """Julian date (UT) of the December solstice."""
    return season(year, "December solstice") - DELTA_T/86400

if __name__ == "__main__":
    # Meeus' worked example: June solstice 1962, JDE 2437837.39245
    print("1962 June solstice JDE %.5f  (book: 2437837.39245)" % season(1962, "June solstice"))
    for y in (2025, 2026):
        for w in MEAN:
            j = season(y, w) - DELTA_T/86400
            print(y, f"{w:18s}", from_jd(j, timezone.utc).strftime("%b %d %H:%M:%S UTC"))
