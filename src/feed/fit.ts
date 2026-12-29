import { LETTERS } from './letters.ts';

export const LARGEST = 34, SMALLEST = 13, LINE = 1.42;

/** Unknown letters count as wide. The small reserve covers rounding on the phone. */
function widthOf(word: string) {
  let sum = 0;
  for (const c of word) sum += LETTERS[c] ?? 900;
  return (sum / 1000) * 1.025;
}

/** Lines a text needs, breaking only between words. `width` is counted in font sizes. */
function lines(words: number[], width: number) {
  const space = widthOf(' ');
  let count = 1, used = 0;
  for (const word of words) {
    if (used && used + space + word > width) { count++; used = word; }
    else used += (used ? space : 0) + word;
  }
  return count;
}

/** Where the text goes: above the sun, with space for the reference below it. */
export function textArea(width: number, height: number, top: number) {
  const side = Math.max(28, (width - 620) / 2), above = top + 36, end = height * 0.685;
  return { side, above, end, width: width - side * 2, height: end - above - 44 };
}

/** The largest comfortable font size at which the verse fits. `scale` is the text size set on the phone. */
export function fit(text: string, width: number, height: number, scale = 1) {
  const wish = Math.round(LARGEST * Math.min(Math.max(scale, 0.8), 1.5));
  return fitBetween(text, width, height, wish, SMALLEST + 1) ?? SMALLEST;
}
/** The largest size from `largest` down to `smallest` at which the text fits, or nothing. */
export function fitBetween(text: string, width: number, height: number, largest: number, smallest: number) {
  const words = text.split(' ').map(widthOf), longest = Math.max(...words);
  for (let size = largest; size >= smallest; size--) {
    if (longest * size <= width && lines(words, width / size) * Math.round(size * LINE) <= height) return size;
  }
  return undefined;
}

/** The same widths by letter code, for `fits`. */
let codes: Uint16Array | undefined;
const widths = () => { if (!codes) { codes = new Uint16Array(0x2100).fill(900); for (const c in LETTERS) if (c.charCodeAt(0) < codes.length) codes[c.charCodeAt(0)] = LETTERS[c]; } return codes; };
/** Whether a text fits at one size: the same answer as `fitBetween`, in one pass without new objects. The widget asks it for every chosen verse. */
export function fits(text: string, width: number, height: number, size: number) {
  const table = widths(), room = (width / size / 1.025) * 1000, space = table[32], most = Math.floor(height / Math.round(size * LINE));
  let count = 1, used = 0, word = 0;
  for (let i = 0; i <= text.length; i++) {
    const code = i === text.length ? 32 : text.charCodeAt(i);
    if (code !== 32) { word += code < 0x2100 ? table[code] : 900; continue; }
    if (word > room) return false;
    if (used && used + space + word > room) { count++; used = word; if (count > most) return false; }
    else used += (used ? space : 0) + word;
    word = 0;
  }
  return count <= most;
}

/** A verse can open or close a quotation that runs over several verses. On a card of its own it gets both marks. */
export function closeQuotes(text: string) {
  if (!/[“”]/.test(text)) return text;
  let open = 0, missing = 0;
  for (const c of text) {
    if (c === '“') open++;
    else if (c === '”') { if (open) open--; else missing++; }
  }
  return '“'.repeat(missing) + text + '”'.repeat(open);
}
