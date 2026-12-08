// Writes app positions for 400 fixed pseudo-random dates (1950-2100) to tests/out_positions.json
import fs from 'fs';
import { positions } from '../app/src/lib/planets.js';
let s = 12345; const rnd = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
const ts = []; for (let i = 0; i < 400; i++) ts.push(Date.UTC(1950, 0, 1) + rnd() * 150 * 365.25 * 86400000);
fs.writeFileSync(new URL('./out_positions.json', import.meta.url), JSON.stringify({ ts, out: ts.map((t) => positions(t).map((r) => [r.key, r.lon])) }));
