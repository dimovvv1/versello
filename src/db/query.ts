export type Book = { id: number; name: string; chapters: number };

/** Usual short forms that are not simply the beginning of a name. Everything is compared without spaces and dots. */
const SHORT: Record<string, string> = {
  gn: 'genesis', ex: 'exodus', lv: 'leviticus', nm: 'numbers', nb: 'numbers', dt: 'deuteronomy', jdg: 'judges', jgs: 'judges', rt: 'ruth', '1sm': '1samuel', '2sm': '2samuel', '1kgs': '1kings', '2kgs': '2kings',
  '1chr': '1chronicles', '2chr': '2chronicles', jb: 'job', ps: 'psalm', pss: 'psalm', psalms: 'psalm', pr: 'proverbs', prv: 'proverbs', qoh: 'ecclesiastes', song: 'songofsolomon', songofsongs: 'songofsolomon', sos: 'songofsolomon',
  is: 'isaiah', jr: 'jeremiah', ezk: 'ezekiel', dn: 'daniel', jl: 'joel', am: 'amos', ob: 'obadiah', jnh: 'jonah', mi: 'micah', na: 'nahum', hb: 'habakkuk', hg: 'haggai', zec: 'zechariah', ml: 'malachi',
  mt: 'matthew', mk: 'mark', mrk: 'mark', lk: 'luke', jn: 'john', jhn: 'john', rm: 'romans', '1cor': '1corinthians', '2cor': '2corinthians', phil: 'philippians', php: 'philippians', phlm: 'philemon', phm: 'philemon',
  '1thes': '1thessalonians', '2thes': '2thessalonians', '1tm': '1timothy', '2tm': '2timothy', ti: 'titus', jas: 'james', jm: 'james', '1pt': '1peter', '2pt': '2peter', '1jn': '1john', '2jn': '2john', '3jn': '3john', rv: 'revelation', revelations: 'revelation',
};
const WHOLE = new Set(['psalms', 'songofsongs', 'revelations']);
const plain = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '');

/** Understands "John 3:16", "ps 23", "1 cor 13,4". Returns nothing if it is not a place in the Bible. */
export function findPlace(input: string, books: Book[]): { book: Book; chapter: number; verse?: number } | undefined {
  const m = /^\s*([1-3]?\s*[a-z][a-z .]*?)\s*(?:(\d+)(?:\s*[:.,]\s*(\d+))?(?:\s*[-–]\s*\d+)?)?\s*$/i.exec(input);
  if (!m) return;
  const name = plain(m[1]), full = SHORT[name] ?? name;
  // A word alone is only a book if it is its whole name. "am", "is" or "song" are far more likely to be words.
  const book = books.find(b => plain(b.name) === full && (m[2] || name === full || WHOLE.has(name))) ?? (m[2] && name.length > 1 ? books.find(b => plain(b.name).startsWith(full)) : undefined);
  if (!book) return;
  // Books with a single chapter are usually quoted by verse: "Jude 24".
  if (book.chapters === 1 && m[2] && !m[3]) return { book, chapter: 1, verse: +m[2] };
  const chapter = m[2] ? +m[2] : 1;
  if (chapter < 1 || chapter > book.chapters) return;
  return { book, chapter, verse: m[3] ? +m[3] : undefined };
}

/** Turns what somebody typed into a safe search: all words must appear, the last one may be unfinished. `cut` drops letters from its end. */
export function toSearch(input: string, cut = 0) {
  const words: string[] = input.toLowerCase().match(/[\p{L}\p{N}]+(?:['’][\p{L}\p{N}]+)*/gu) ?? [];
  if (cut) {
    const last = words.pop() ?? '';
    if (last.length - cut < 3) return '';
    words.push(last.slice(0, -cut));
  }
  return words.map((w, i) => {
    const word = `"${w.replace(/['’]/g, ' ')}"`;
    return i === words.length - 1 && w.length > 1 ? `(${word} OR ${word} *)` : word;
  }).join(' AND ');
}
