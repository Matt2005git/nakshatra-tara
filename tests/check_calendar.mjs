// Compare every 2026 Nakshatra change with a calendar file in New York time (for example the Astroved 2026 calendar markdown).
// The calendar itself is not stored in this repo. Run: node tests/check_calendar.mjs path/to/calendar.md
import fs from 'fs';
import * as A from '../app/src/lib/astro.js';
const txt = fs.readFileSync(process.argv[2], 'utf8').replace(/<[^>]+>|\*\*/g, ' ');
const alias = { 'Purva Ashadha': ['Purvashada', 'P. Ashadha'], 'Uttara Ashadha': ['Uttarashada', 'U. Ashadha'], Mula: ['Moola', 'Mula'], Jyeshtha: ['Jyeshta', 'Jyeshtha'], Mrigashira: ['Mrigasira', 'Mrigashira'], 'Purva Bhadrapada': ['Purvabhadra', 'P. Bhadrapada'], 'Uttara Bhadrapada': ['Uttarabhadra', 'U. Bhadrapada'], 'Purva Phalguni': ['P. Phalguni', 'Purva Phalguni'], 'Uttara Phalguni': ['U. Phalguni', 'Uttara Phalguni'] };
const fmt = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hour12: false, hour: '2-digit', minute: '2-digit' });
const sp = A.spans(Date.UTC(2026, 0, 1, 5), Date.UTC(2027, 0, 1, 5));
let ok = 0; const miss = [];
for (const s of sp) {
  const p = Object.fromEntries(fmt.formatToParts(new Date(s.start)).map((x) => [x.type, x.value]));
  const mins = (+p.hour % 24) * 60 + +p.minute; let found = false;
  for (const n of alias[s.name] || [s.name]) {
    const re = new RegExp(n.replace('.', '\\.') + '\\s*:\\s*(\\d{2}):(\\d{2})', 'g'); let m;
    while ((m = re.exec(txt))) { const d = ((+m[1] * 60 + +m[2] - mins + 720) % 1440 + 1440) % 1440 - 720; if (Math.abs(d) <= 1) found = true; }
  }
  found ? ok++ : miss.push(`${s.name} ${new Date(s.start).toISOString()}`);
}
console.log(`${ok} of ${sp.length} changes within 1 minute`); if (miss.length) console.log(miss.join('\n'));
