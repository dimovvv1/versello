/** Lists feed entries that may not make sense on their own.  node tools/review-feed.mts [--all] */
import { DatabaseSync } from 'node:sqlite';
const db = new DatabaseSync('assets/bible/bsb.db', { readOnly: true });
const rows = db.prepare(`SELECT f.first, f.last, b.name, (SELECT group_concat(text, ' ') FROM (SELECT text FROM verses WHERE id BETWEEN f.first AND f.last ORDER BY id)) AS text
  FROM feed f JOIN books b ON b.id = f.first / 1000000 ORDER BY f.first`).all() as { first: number; last: number; name: string; text: string }[];
const count = (s: string, c: string) => s.split(c).length - 1;
let shown = 0;
for (const r of rows) {
  const why: string[] = [];
  if (!/^[“‘]*[A-Z]/.test(r.text)) why.push('starts inside a sentence');
  if (!/[.!?][”’]*$/.test(r.text)) why.push('sentence is not finished');
  if (/^[“‘]*(So|For|But|Therefore|Then|He|They|These|because|who|Instead|However)\b/.test(r.text)) why.push('refers back');
  if (count(r.text, '“') !== count(r.text, '”')) why.push('open quotation');
  if (r.text.length > 420) why.push('long');
  if (!why.length && !process.argv.includes('--all')) continue;
  shown++;
  console.log(`${r.name} ${Math.floor(r.first / 1000) % 1000}:${r.first % 1000}${r.last > r.first ? '-' + (r.last % 1000) : ''} [${why.join(', ')}] ${r.text}`);
}
console.log(`${shown} of ${rows.length}`);
