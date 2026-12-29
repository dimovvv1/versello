import type { SQLiteDatabase } from 'expo-sqlite';
import { closeQuotes } from '../feed/fit.ts';
import { toSearch, type Book } from './query.ts';

export type Verse = { first: number; last: number; text: string; reference: string };

/** All verses of the feed. A few hundred short texts, so they are read once and scrolling never waits for the database. */
export function readFeed(bible: SQLiteDatabase): Verse[] {
  // One long text instead of 2,300 rows: handing over single rows took a quarter of the start.
  const rows: [first: number, last: number, name: string, text: string][] = JSON.parse(bible.getFirstSync<{ list: string }>(
    `SELECT json_group_array(json_array(first, last, name, text)) AS list FROM (SELECT f.first, f.last, b.name, v.text FROM feed f JOIN verses v ON v.id BETWEEN f.first AND f.last JOIN books b ON b.id = f.first / 1000000 ORDER BY v.id)`)!.list);
  const feed: Verse[] = [];
  for (const [first, last, name, text] of rows) {
    const previous = feed[feed.length - 1];
    if (previous?.first === first) previous.text += ' ' + text;
    else feed.push({ first, last, text, reference: reference(name, first, last) });
  }
  for (const verse of feed) verse.text = closeQuotes(verse.text);
  return feed;
}

let feed: Verse[] | undefined;
/** The same list for the app and its widgets, read once while the app runs. The Bible never changes meanwhile. */
export const feedOf = (bible: SQLiteDatabase) => (feed ??= readFeed(bible));

/** The whole Bible as pages, one verse each, without the numbers this translation leaves out. Texts are read chapter by chapter. */
export function createPages(bible: SQLiteDatabase, books: Book[]) {
  const ids = bible.getFirstSync<{ ids: string }>('SELECT group_concat(id) AS ids FROM (SELECT id FROM verses WHERE text IS NOT NULL ORDER BY id)')!.ids.split(',').map(Number);
  const chapters = new Map<number, Map<number, Verse>>();
  const verseAt = (place: number) => {
    const id = ids[place], key = Math.floor(id / 1000), name = books[Math.floor(id / 1_000_000) - 1].name;
    let chapter = chapters.get(key);
    if (!chapter) {
      chapter = new Map(readChapter(bible, Math.floor(key / 1000), key % 1000).flatMap(l => (l.text === null ? [] : [[l.id, { first: l.id, last: l.id, text: closeQuotes(l.heading ? `${l.heading} ${l.text}` : l.text), reference: reference(name, l.id, l.id) }] as const])));
      chapters.set(key, chapter);
    }
    return chapter.get(id)!;
  };
  /** The place of a verse. If it is left out, the next one. */
  const placeOf = (id: number) => {
    let low = 0, high = ids.length - 1;
    while (low < high) { const middle = (low + high) >> 1; if (ids[middle] < id) low = middle + 1; else high = middle; }
    return low;
  };
  return { total: ids.length, verseAt, placeOf };
}

export function reference(book: string, first: number, last: number) {
  const chapter = Math.floor(first / 1000) % 1000, from = first % 1000, to = last % 1000;
  return `${book} ${chapter}:${from}${to > from ? '–' + to : ''}`;
}

export const readBooks = (bible: SQLiteDatabase) => bible.getAllSync<Book>('SELECT id, name, chapters FROM books ORDER BY id');

/** `text` is null where this translation leaves a verse number out. */
export type Line = { id: number; text: string | null; heading: string | null };
export function readChapter(bible: SQLiteDatabase, book: number, chapter: number) {
  const start = book * 1_000_000 + chapter * 1_000;
  return bible.getAllSync<Line>('SELECT v.id, v.text, h.text AS heading FROM verses v LEFT JOIN headings h ON h.id = v.id WHERE v.id BETWEEN ? AND ? ORDER BY v.id', start, start + 999);
}

export function readText(bible: SQLiteDatabase, first: number, last: number) {
  return bible.getAllSync<{ text: string | null }>('SELECT text FROM verses WHERE id BETWEEN ? AND ? ORDER BY id', first, last).map(r => r.text).filter(Boolean).join(' ');
}

/** Marks around the words that were found. They never appear in the text itself. */
export const OPEN = '\u0001', CLOSE = '\u0002', MOST = 100;
export async function search(bible: SQLiteDatabase, input: string) {
  // The index knows word stems. "righteousnes" is no beginning of the stem "righteous", so an unfinished word is shortened until it fits.
  for (let cut = 0; cut <= 4; cut++) {
    const query = toSearch(input, cut);
    if (!query) break;
    const [hits, total] = await Promise.all([
      bible.getAllAsync<{ id: number; text: string }>(`SELECT rowid AS id, highlight(search, 0, char(1), char(2)) AS text FROM search WHERE search MATCH ? ORDER BY rank LIMIT ${MOST}`, query),
      bible.getFirstAsync<{ n: number }>('SELECT count(*) AS n FROM search WHERE search MATCH ?', query),
    ]);
    if (hits.length) return { hits, total: total?.n ?? hits.length };
  }
  return { hits: [], total: 0 };
}
