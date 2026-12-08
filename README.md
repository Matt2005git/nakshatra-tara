# Nakshatra and Tara (Sydney)

Live page: https://matt2005git.github.io/nakshatra-tara/

Shows the Moon Nakshatra for any date in local time for a chosen place (default Sydney; 22 preset cities or custom coordinates and time zone, daylight saving handled automatically), with start and end times, and the Tara counted from a chosen birth Nakshatra (remembered per device). Also shows sunrise, sunset and Rahu Kaal for the day, and a Planets tab (current time by default, or any chosen date and time) with sidereal positions, Nakshatra and pada, and a North Indian Lagna chart for Sydney.

- Sidereal Moon, Lahiri ayanamsa, Meeus lunar series, computed in the browser.
- Checked against Swiss Ephemeris (within 10 arcseconds, 1900 to 2100) and all 362 Nakshatra changes in the Astroved 2026 calendar (within 1 minute).
- Planets, Ascendant and Rahu (true node) via astronomy-engine, checked against Swiss Ephemeris 1950 to 2100: typical error under 10 arcseconds, worst case about 1 arcminute.
- Sunrise and sunset use the Sun's upper edge with refraction, the Drik Panchang convention. Rahu Kaal matches Drik for Sydney. The Astroved calendar uses the Sun's centre without refraction, so its New York times differ by a few minutes.
- Range: 1900 to 2100.

`index.html` is the bundled page, built from the project in `app/`.

## Install as a phone app

Open the live page in Chrome (Android) and choose "Install app" or "Add to Home screen" from the menu. On iPhone, open it in Safari, tap Share, then "Add to Home Screen". It opens full screen with its own icon and works offline after the first visit.

After rebuilding `index.html`, run `python3 add_pwa.py index.html` to re-add the app tags.

## Rebuild and test

Needs Node 18+, pnpm (`npm i -g pnpm`) and Python 3.

```
bash build.sh                                   # install, bundle, copy to index.html, add app tags
node tests/rahu_kaal_textbook.mjs               # Rahu Kaal rule, 14 textbook windows
node tests/dump_positions.mjs && python3 tests/verify_vs_swisseph.py   # needs pip install pyswisseph
node tests/check_calendar.mjs <calendar.md>     # optional, 2026 Nakshatra changes vs a New York calendar
python3 tests/smoke_test.py                     # needs pip install playwright; playwright install chromium
python3 tests/site_down_test.py                 # app still opens if the site returns 404 or is unreachable
```

Source: `app/src/App.tsx` (interface), `app/src/lib/astro.js` (Moon, Nakshatra, Tara, Sinhala names), `app/src/lib/planets.js` (planets, Ascendant, node, sunrise, Rahu Kaal).
