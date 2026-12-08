"""Compare app positions with Swiss Ephemeris (Lahiri, Sydney Ascendant).
Run: pip install pyswisseph ; node tests/dump_positions.mjs ; python3 tests/verify_vs_swisseph.py
Pass mark: every body worst error under 90 arcsec."""
import json, os, sys, swisseph as swe
swe.set_sid_mode(swe.SIDM_LAHIRI)
d = json.load(open(os.path.join(os.path.dirname(__file__), 'out_positions.json')))
lat, lon = -(33 + 52/60 + 4/3600), 151 + 12/60 + 26/3600
B = {'Sun': swe.SUN, 'Moon': swe.MOON, 'Mars': swe.MARS, 'Mercury': swe.MERCURY, 'Jupiter': swe.JUPITER, 'Venus': swe.VENUS,
     'Saturn': swe.SATURN, 'Rahu': swe.TRUE_NODE, 'Uranus': swe.URANUS, 'Neptune': swe.NEPTUNE, 'Pluto': swe.PLUTO}
err = {}
for ms, rows in zip(d['ts'], d['out']):
    jd = ms / 86400000 + 2440587.5
    for k, l in rows:
        if k == 'Ketu': continue
        ref = swe.houses_ex(jd, lat, lon, b'W', swe.FLG_SIDEREAL)[1][0] if k == 'Asc' else swe.calc_ut(jd, B[k], swe.FLG_SIDEREAL | swe.FLG_MOSEPH)[0][0]
        err.setdefault(k, []).append(abs((l - ref + 540) % 360 - 180) * 3600)
bad = 0
for k, v in err.items():
    v.sort(); print(f"{k:8} median {v[len(v)//2]:6.1f}\"  worst {v[-1]:6.1f}\"")
    bad += v[-1] > 90
sys.exit(1 if bad else 0)
