// Checks the Rahu Kaal rule against two textbook examples (sunrise 6:00/sunset 18:00 and 7:00/17:40).
// Run: node tests/rahu_kaal_textbook.mjs
import { rahuKaal } from '../app/src/lib/planets.js';
const f = (ms) => { const m = Math.round(ms / 60000); return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; };
const expected = {
  '06:00-18:00': ['16:30-18:00', '07:30-09:00', '15:00-16:30', '12:00-13:30', '13:30-15:00', '10:30-12:00', '09:00-10:30'],
  '07:00-17:40': ['16:20-17:40', '08:20-09:40', '15:00-16:20', '12:20-13:40', '13:40-15:00', '11:00-12:20', '09:40-11:00'],
};
let fail = 0;
for (const [day, list] of Object.entries(expected)) {
  const [r, s] = day.split('-').map((t) => { const [h, m] = t.split(':').map(Number); return (h * 60 + m) * 60000; });
  list.forEach((want, wd) => { const k = rahuKaal(r, s, wd); const got = `${f(k.start)}-${f(k.end)}`; if (got !== want) { fail++; console.log('FAIL', day, wd, got, want); } });
}
console.log(fail ? `${fail} failures` : 'Rahu Kaal: all 14 windows match');
process.exit(fail ? 1 : 0);
