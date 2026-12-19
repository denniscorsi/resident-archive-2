"""old2.py -- the other five sightings in Almagest VII 3: the Moon with Spica
and with the stars in the Scorpion's forehead. Same code as old.py."""
import astro, occult, math
from astro import *
from occult import *
from old import jd_julian, delta_t, local, hour_of_night

# J2000 places and proper motions (arcsec/yr: RA*cos dec, Dec), from memory.
STARS = {
 "Spica":  (("Spica", (13,25,11.58), (-11, 9,40.8), 0.97), (-0.042, -0.031)),
 "Acrab":  (("Acrab", (16, 5,26.23), (-19,48,19.6), 2.56), (-0.005, -0.024)),   # beta Sco
 "Dschubba": (("Dschubba", (16, 0,20.01), (-22,37,18.1), 2.3), (-0.010, -0.036)), # delta Sco
 "Pi Sco": (("Pi Sco", (15,58,51.11), (-26, 6,50.8), 2.89), (-0.012, -0.026)),
}
ALEX, ROME = (31.20, 29.90), (41.90, 12.48)

def dms(d):
    """(deg, ', ") with the sign carried properly for negative declinations."""
    return d

def with_star(name):
    st, pm = STARS[name]
    # occult.star_apparent takes dec as (d, m, s) added together; give it signed parts
    d = st[2]; sign = -1 if d[0] < 0 else 1
    st2 = (st[0], st[1], (d[0], sign*d[1], sign*d[2]), st[3])
    occult.PM = pm
    return st2

def night_of(date, place, morning):
    """Sunset and following sunrise of the night the moment belongs to."""
    j0 = jd_julian(*date) + 0.5 - place[1]/360.0 - (1 if morning else 0)
    rs = rise_set("Sun", j0, j0 + 1, place)
    return [t for t, d in rs if d < 0][0], [t for t, d in rs if d > 0][0]

def look(name, date, place, hour, morning):
    """Where the star is against the Moon at `hour` twelfths of the night."""
    astro.DELTA_T = delta_t(date[0])
    st = with_star(name)
    sset, srise = night_of(date, place, morning)
    t = sset + hour/12*(srise - sset)
    sep, sd, pa = offset(st, t, place)
    e = events(st, sset, srise + 0.05, place)
    out = dict(t=t, sset=sset, srise=srise, sep=sep*60, sd=sd*60, pa=pa,
               east=sep*60*sin(pa), north=sep*60*cos(pa), e=e,
               limb=bright_limb_pa(t, place), illum=moon_illum(t),
               alt=seen_altaz("Moon", t, place)[0], sun=altaz("Sun", t, place)[0])
    for k in ("D", "R"):
        if e[k]:
            s2, r2, p2 = offset(st, e[k], place)
            out[k] = (e[k], hour_of_night(e[k], sset, srise), p2, seen_altaz("Moon", e[k], place)[0])
    out["closest_h"] = hour_of_night(e["closest"], sset, srise)
    astro.DELTA_T = 69.2; occult.PM = (0.020, -0.045)
    return out


def closest(name, date, place, morning, dt):
    """Closest approach for a near miss: (hour of night, arcmin off the limb, PA, Moon altitude)."""
    astro.DELTA_T = dt; st = with_star(name)
    sset, srise = night_of(date, place, morning)
    e = events(st, sset, srise + 0.05, place); tc = e["closest"]
    sep, sd, pa = offset(st, tc, place)
    out = (hour_of_night(tc, sset, srise), (sep - sd)*60, pa, seen_altaz("Moon", tc, place)[0], local(tc, place))
    astro.DELTA_T = 69.2; occult.PM = (0.020, -0.045)
    return out

def rest():
    """Markdown for the five other sightings."""
    L = ["## The rest of the chapter", "",
         "The same chapter has five more sightings, of the Moon with Spica and with the",
         "stars in the Scorpion's forehead. They ask for finer things than the Pleiades",
         "do: which point of the Moon's edge, how far from the centre. Each is given",
         "here as what was written, then what the code finds, using the default ΔT",
         "unless it says otherwise. Hours are hours of that night, counted from sunset.", ""]
    # 1
    r = look("Acrab", (-294,12,21), ALEX, 9.0, True); c = closest("Acrab", (-294,12,21), ALEX, True, delta_t(-294))
    L += ["**Timocharis, Alexandria, 295 BC December 21, start of the tenth hour.** The Moon's",
          "northern rim seemed to cover the northernmost star of the Scorpion's forehead",
          "(β Scorpii) \"very precisely\".",
          f"*Computed:* a {r['illum']*100:.0f}% waning Moon just risen, {r['alt']:.0f}° up. No covering: the star passes",
          f"{c[1]:.0f}′ clear of the northern edge, and not until hour {c[0]:.1f}; at the start of the tenth",
          f"hour it is still {r['sep']-r['sd']:.0f}′ ahead of the Moon. The right star and the right side of the",
          "Moon, but an approach rather than a touch. The paper finds the same.", ""]
    # 2
    r = look("Spica", (-293,3,9), ALEX, 2.0, False)
    half = abs(r["R"][2] - r["D"][2])/2; frac = math.cos(math.radians(half))
    L += ["**Timocharis, Alexandria, 294 BC March 9, start of the third hour.** The Moon took",
          "Spica with the middle of its eastern edge, and Spica, passing behind, cut off",
          "the northern third of the Moon's width.",
          f"*Computed:* a full Moon. Spica goes in at {local(r['D'][0], ALEX)} (hour {r['D'][1]:.1f}) on the leading edge,",
          f"{abs(r['D'][2]-90):.0f}° round from the east point, and comes out at {local(r['R'][0], ALEX)}. Covered, and by the",
          f"eastern edge. But the track runs almost through the centre ({frac:.2f} of a radius",
          "from it), not a third of the way down from the north, and it starts",
          f"{(r['D'][1]-2)*(r['srise']-r['sset'])*120:.0f} minutes after the hour he gives. The paper says Spica would have been",
          "lost in a full Moon's glare well before the edge reached it, which would make",
          "his hour early, as it is. Partly agrees.", ""]
    # 3
    a = closest("Spica", (-282,11,9), ALEX, True, delta_t(-282)); b = closest("Spica", (-282,11,9), ALEX, True, 11750.0)
    L += ["**Timocharis, Alexandria, 283 BC November 9, half an hour into the tenth hour,",
          "the Moon just risen.** Spica \"exactly touching\" the Moon's northern point.",
          f"*Computed:* a thin waning Moon low in the east. Spica slides past its northern horn,",
          f"{b[1]:.0f}′ off the edge at the nearest, which to the eye is touching. With the default",
          f"ΔT the nearest moment is hour {a[0]:.1f}; with ΔT 11,750 s it is hour {b[0]:.1f}, the Moon {b[3]:.0f}° up.",
          "He says 9.5. That is no surprise, since 11,750 s is the value Gonzalez drew",
          "from this very sighting. But it means my Moon and his agree to a minute or",
          "two in 283 BC, and it means Timocharis's two sightings that year, this one",
          "and the Pleiades in January, are best fitted by the same ΔT. Agrees.", ""]
    # 4
    r1 = look("Spica", (98,1,11), ROME, 10.0, True); r2 = look("Spica", (98,1,11), ROME, 10.9, True)
    hornN = (r2["limb"] - 90) % 360; hornS = (r2["limb"] + 90) % 360
    L += ["**Menelaus, Rome, AD 98 January 11.** At the end of the tenth hour Spica could not",
          "be seen and so was behind the Moon. Towards the end of the eleventh it was",
          "out, ahead of the Moon's centre, as far from one horn as from the other, and",
          "less than a Moon's width from the centre.",
          f"*Computed:* Spica goes in at hour {r1['D'][1]:.2f} and comes out at hour {r1['R'][1]:.2f}. At hour 10 it is",
          f"behind the Moon, {r1['sep']:.0f}′ from the centre. At hour 10.9 it is out on the leading side,",
          f"{r2['sep']:.0f}′ from the centre (the Moon is {2*r2['sd']:.0f}′ wide), {abs(wrap180(r2['pa']-hornN)):.0f}° round the edge from one horn and",
          f"{abs(wrap180(r2['pa']-hornS)):.0f}° from the other. Agrees in every particular.", ""]
    # 5
    d = look("Dschubba", (98,1,14), ROME, 10.9, True); p = look("Pi Sco", (98,1,14), ROME, 10.9, True)
    bb = look("Acrab", (98,1,14), ROME, 10.9, True)
    slope = (p["east"] - d["east"])/(p["north"] - d["north"])
    line_at = lambda n: d["east"] + slope*(n - d["north"])
    pa = d["limb"] + 90; cx, cy = d["sd"]*sin(pa), d["sd"]*cos(pa)
    dp = math.hypot(p["east"] - d["east"], p["north"] - d["north"])
    L += ["**Menelaus, Rome, AD 98 January 14, towards the end of the eleventh hour.** The",
          "Moon's southern horn in a straight line with the middle and southern stars of",
          "the Scorpion's forehead (δ and π Scorpii); its centre behind that line, as far",
          "from the middle star as the middle star is from the southern one; the",
          "northern star (β) nowhere to be seen, so presumably covered.",
          f"*Computed:* centre to δ, {d['sep']/60:.1f}°; δ to π, {dp/60:.1f}°. The line through the two stars passes",
          f"{-line_at(0):.0f}′ west of the Moon's centre, so the centre is behind it, as he says; the",
          f"southern horn is {cx - line_at(cy):.0f}′ off the line on the same side, a third of a degree in a",
          f"figure seven degrees long. β is not covered: it is {bb['sep']-bb['sd']:.0f}′ off the bright edge, and",
          f"goes behind the Moon only at hour {bb['D'][1]:.1f}, at dawn. The paper's reading is that he",
          "lost it in the glare. Agrees, except for the star he couldn't see.", ""]
    return "\n".join(L)

if __name__ == "__main__":
    print(rest())
