/** Makes a font with only the icons the app uses and lists them. Run it after using a new icon:  node tools/icons.mts */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

const from = 'node_modules/@expo/vector-icons/build/vendor/react-native-vector-icons', all: Record<string, number> = JSON.parse(readFileSync(`${from}/glyphmaps/Ionicons.json`, 'utf8'));
const files = ['src', 'tools/test'].flatMap(dir => (readdirSync(dir, { recursive: true }) as string[]).filter(f => /\.tsx?$/.test(f) && !/icons\.ts$|licences|catalogue|pictures|letters/.test(f)).map(f => `${dir}/${f}`));
const words = new Set(files.flatMap(f => [...readFileSync(f, 'utf8').matchAll(/['"]([a-z][a-z-]*)['"]/g)].map(m => m[1])));
// The tabs have an outlined form of their icon.
for (const w of [...words]) words.add(`${w}-outline`);
const names = Object.keys(all).filter(n => words.has(n)).sort(), codes = new Set(names.map(n => all[n]));

const b = readFileSync(`${from}/Fonts/Ionicons.ttf`), tables = new Map<string, Buffer>();
for (let i = 0; i < b.readUInt16BE(4); i++) { const at = 12 + i * 16; tables.set(b.toString('latin1', at, at + 4), Buffer.from(b.subarray(b.readUInt32BE(at + 8), b.readUInt32BE(at + 8) + b.readUInt32BE(at + 12)))); }
/** Which picture belongs to a code. */
function glyphs() {
  const cmap = tables.get('cmap')!, out = new Map<number, number>();
  for (let i = 0; i < cmap.readUInt16BE(2); i++) {
    const at = cmap.readUInt32BE(8 + i * 8);
    if (cmap.readUInt16BE(at) !== 4) continue;
    const n = cmap.readUInt16BE(at + 6) / 2;
    for (let s = 0; s < n; s++) {
      const end = cmap.readUInt16BE(at + 14 + s * 2), start = cmap.readUInt16BE(at + 16 + n * 2 + s * 2), delta = cmap.readUInt16BE(at + 16 + n * 4 + s * 2), place = at + 16 + n * 6 + s * 2, range = cmap.readUInt16BE(place);
      for (const c of codes) if (c >= start && c <= end) { const g = range ? cmap.readUInt16BE(place + range + (c - start) * 2) : c; out.set(c, (g + delta) & 0xffff); }
    }
  }
  return out;
}
const known = glyphs(), missing = names.filter(n => !known.get(all[n]));
if (missing.length) throw new Error(`Not in the font: ${missing}`);
// Every picture keeps its number, those not in use become empty.
const long = tables.get('head')!.readInt16BE(50) === 1, loca = tables.get('loca')!, glyf = tables.get('glyf')!, count = tables.get('maxp')!.readUInt16BE(4), place = (g: number) => (long ? loca.readUInt32BE(g * 4) : loca.readUInt16BE(g * 2) * 2);
const keep = new Set([0, ...known.values()]);
for (const g of keep) { const at = place(g); if (place(g + 1) > at && glyf.readInt16BE(at) < 0) throw new Error('A picture made of others, not supported'); }
const parts: Buffer[] = [], places = Buffer.alloc((count + 1) * 4);
let size = 0;
for (let g = 0; g < count; g++) { places.writeUInt32BE(size, g * 4); if (keep.has(g)) { const part = glyf.subarray(place(g), place(g + 1)), full = Buffer.concat([part, Buffer.alloc(-part.length & 3)]); parts.push(full); size += full.length; } }
places.writeUInt32BE(size, count * 4);
tables.set('glyf', Buffer.concat(parts)); tables.set('loca', places); tables.get('head')!.writeInt16BE(1, 50); tables.get('head')!.writeUInt32BE(0, 8);
const post = Buffer.from(tables.get('post')!.subarray(0, 32)); post.writeUInt32BE(0x00030000, 0); tables.set('post', post);
for (const t of tables.keys()) if (!['OS/2', 'cmap', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post'].includes(t)) tables.delete(t);

const sum = (d: Buffer) => { let s = 0; for (let i = 0; i < d.length; i += 4) s = (s + d.readUInt32BE(i)) >>> 0; return s; };
const list = [...tables].sort(([a], [c]) => (a < c ? -1 : 1)), power = Math.floor(Math.log2(list.length)), head = Buffer.alloc(12 + list.length * 16), bodies: Buffer[] = [];
head.writeUInt32BE(0x00010000, 0); head.writeUInt16BE(list.length, 4); head.writeUInt16BE(2 ** power * 16, 6); head.writeUInt16BE(power, 8); head.writeUInt16BE(list.length * 16 - 2 ** power * 16, 10);
let at = head.length, headAt = 0;
list.forEach(([name, data], i) => { const full = Buffer.concat([data, Buffer.alloc(-data.length & 3)]), row = 12 + i * 16; if (name === 'head') headAt = at; head.write(name, row, 'latin1'); head.writeUInt32BE(sum(full), row + 4); head.writeUInt32BE(at, row + 8); head.writeUInt32BE(data.length, row + 12); bodies.push(full); at += full.length; });
const font = Buffer.concat([head, ...bodies]); font.writeUInt32BE((0xb1b0afba - sum(font)) >>> 0, headAt + 8);
writeFileSync('assets/icons.ttf', font);
writeFileSync('src/ui/icons.ts', `/** Written by tools/icons.mts: the icons in assets/icons.ttf and their codes. From Ionicons (MIT). */\nexport const ICONS = {\n${names.map(n => `  '${n}': ${all[n]},`).join('\n')}\n};\n`);
console.log(names.length, 'icons,', font.length, 'bytes instead of', b.length);
