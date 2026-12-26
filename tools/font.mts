/** Reads letter widths from a TrueType file, to lay out text in the tests as the phone does. */
import { readFileSync } from 'node:fs';
export function font(file: string) {
  const b = readFileSync(file), table: Record<string, number> = {};
  for (let i = 0; i < b.readUInt16BE(4); i++) table[b.toString('latin1', 12 + i * 16, 16 + i * 16)] = b.readUInt32BE(20 + i * 16);
  const units = b.readUInt16BE(table.head + 18), metrics = b.readUInt16BE(table.hhea + 34);
  let map = 0;
  for (let i = 0; i < b.readUInt16BE(table.cmap + 2); i++) { const at = table.cmap + b.readUInt32BE(table.cmap + 8 + i * 8); if (b.readUInt16BE(at) === 4) map = at; }
  const n = b.readUInt16BE(map + 6) / 2;
  const glyph = (c: number) => {
    for (let i = 0; i < n; i++) {
      const start = b.readUInt16BE(map + 16 + n * 2 + i * 2);
      if (c > b.readUInt16BE(map + 14 + i * 2)) continue;
      if (c < start) return 0;
      const delta = b.readUInt16BE(map + 16 + n * 4 + i * 2), at = map + 16 + n * 6 + i * 2, range = b.readUInt16BE(at);
      if (!range) return (c + delta) & 0xffff;
      const g = b.readUInt16BE(at + range + (c - start) * 2);
      return g && (g + delta) & 0xffff;
    }
    return 0;
  };
  const known = new Map<string, number>();
  const width = (s: string) => [...s].reduce((sum, c) => {
    if (!known.has(c)) { const g = glyph(c.codePointAt(0)!); if (!g) throw new Error('No such letter in the font: ' + c); known.set(c, b.readUInt16BE(table.hmtx + Math.min(g, metrics - 1) * 4) / units); }
    return sum + known.get(c)!;
  }, 0);
  return { width, lines(text: string, size: number, room: number) {
    let count = 1, used = 0;
    for (const word of text.split(' ')) { const w = width(word) * size, gap = used ? width(' ') * size : 0; if (used && used + gap + w > room) { count++; used = w; } else used += gap + w; }
    return count;
  } };
}
