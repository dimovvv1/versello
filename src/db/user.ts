import type { SQLiteDatabase } from 'expo-sqlite';

/** Everything that belongs to the person. A file of its own, so a new Bible file can never delete it. */
export function prepareUser(db: SQLiteDatabase) {
  db.execSync(`
    PRAGMA journal_mode = WAL;
    CREATE TABLE IF NOT EXISTS saved (first INTEGER NOT NULL, last INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (first, last));
    CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS chapters_read (chapter INTEGER PRIMARY KEY, times INTEGER NOT NULL, at INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS finished (reading INTEGER PRIMARY KEY, at INTEGER NOT NULL, shown INTEGER NOT NULL);`);
}
const read = (db: SQLiteDatabase, key: string) => db.getFirstSync<{ value: number }>('SELECT value FROM state WHERE key = ?', key)?.value;
const write = (db: SQLiteDatabase, key: string, value: number) => db.runAsync('INSERT OR REPLACE INTO state VALUES (?, ?)', key, value);
/** Several values at once, so they always belong together. */
function writeAll(db: SQLiteDatabase, values: Record<string, number>) {
  const list = Object.entries(values);
  return db.runAsync(`INSERT OR REPLACE INTO state VALUES ${list.map(() => '(?, ?)').join(', ')}`, ...list.flat());
}

export function readPlace(db: SQLiteDatabase) {
  let seed = read(db, 'seed');
  if (seed === undefined) {
    seed = Math.floor(Math.random() * 2 ** 31);
    db.runSync('INSERT OR REPLACE INTO state VALUES (?, ?)', 'seed', seed);
  }
  return { seed, position: read(db, 'position') ?? 0 };
}
export const writePosition = (db: SQLiteDatabase, position: number) => write(db, 'position', position);

export const readLastChapter = (db: SQLiteDatabase) => read(db, 'chapter');
/** The verse at the top of the reading page. */
export const writeReading = (db: SQLiteDatabase, verse: number) => writeAll(db, { mode: READING, chapter: Math.floor(verse / 1000), verse });

/** The verse at which scrolling through the whole Bible stopped. A verse number, so it fits every Bible file. */
export const readScroll = (db: SQLiteDatabase) => read(db, 'scroll');
export const writeScroll = (db: SQLiteDatabase, verse: number) => writeAll(db, { mode: SCROLLING, scroll: verse });

const READING = 0, SCROLLING = 1;
/** Where the person was last in the Bible, either reading or scrolling. Before 2.1.0 it was not known which came last. */
export function readLastPlace(db: SQLiteDatabase): { scrolling: boolean; verse: number } | undefined {
  const mode = read(db, 'mode'), scroll = readScroll(db), chapter = readLastChapter(db);
  if (scroll && (mode === SCROLLING || !chapter)) return { scrolling: true, verse: scroll };
  if (!chapter) return undefined;
  const verse = read(db, 'verse');
  return { scrolling: false, verse: verse && Math.floor(verse / 1000) === chapter ? verse : chapter * 1000 + 1 };
}

/** How often each chapter was read to its end. Chapters are numbers like 43003 for John 3. */
export const readProgress = (db: SQLiteDatabase) => new Map(db.getAllSync<{ chapter: number; times: number }>('SELECT chapter, times FROM chapters_read').map(r => [r.chapter, r.times]));
/** `whole`: it was read from its beginning, so it always counts. Opening only the end of a chapter again within a minute does not. */
export function countChapter(db: SQLiteDatabase, chapter: number, now = Date.now(), whole = false) {
  return db.runAsync('INSERT INTO chapters_read VALUES (?, 1, ?) ON CONFLICT (chapter) DO UPDATE SET times = times + 1, at = excluded.at WHERE ? OR abs(excluded.at - at) >= 60000', chapter, now, whole ? 1 : 0);
}

/** The days on which the whole Bible was finished, up to three. */
export const readFinished = (db: SQLiteDatabase) => db.getAllSync<{ reading: number; at: number; shown: number }>('SELECT reading, at, shown FROM finished ORDER BY reading');
/** Writes down a full reading as soon as every one of the `chapters` was read often enough. */
export function noteFinished(db: SQLiteDatabase, chapters: number, now = Date.now()) {
  const { n, least } = db.getFirstSync<{ n: number; least: number | null }>('SELECT count(*) AS n, min(times) AS least FROM chapters_read')!;
  if (n < chapters) return;
  // The second reading has no page of its own.
  for (let reading = 1; reading <= Math.min(least ?? 0, 3); reading++) db.runSync('INSERT OR IGNORE INTO finished VALUES (?, ?, ?)', reading, now, reading === 2 ? 1 : 0);
}
/** The page that is still waiting to be seen: 1, 3 or nothing. */
export const waitingPage = (db: SQLiteDatabase) => db.getFirstSync<{ reading: number | null }>('SELECT max(reading) AS reading FROM finished WHERE shown = 0')?.reading ?? undefined;
export const pageSeen = (db: SQLiteDatabase, reading: number) => db.runSync('UPDATE finished SET shown = 1 WHERE reading <= ?', reading);

/** What people can delete. Each in one step, so nothing is left half deleted. The Bible itself is another file. */
export const clearReading = (db: SQLiteDatabase) => db.execSync(`BEGIN; DELETE FROM chapters_read; DELETE FROM finished; DELETE FROM state WHERE key IN ('chapter', 'verse', 'scroll', 'mode', 'goldSeen'); UPDATE state SET value = 0 WHERE key = 'look' AND value >= 4; COMMIT;`);
export const clearSaved = (db: SQLiteDatabase) => db.execSync('DELETE FROM saved;');
export const clearEverything = (db: SQLiteDatabase) => db.execSync('BEGIN; DELETE FROM chapters_read; DELETE FROM finished; DELETE FROM saved; DELETE FROM state; COMMIT;');

const HOUR = 45 * 60_000;
/** The place of the verse on the home screen. It moves on when almost an hour has passed, so drawing again keeps the verse. */
export function readWidgetPlace(db: SQLiteDatabase, now = Date.now()) {
  const place = read(db, 'widget'), at = read(db, 'widgetAt');
  if (place !== undefined && at !== undefined && Math.abs(now - at) < HOUR) return place;
  const next = place === undefined ? 0 : place + 1;
  db.runSync('INSERT OR REPLACE INTO state VALUES (?, ?), (?, ?)', 'widget', next, 'widgetAt', now);
  return next;
}

/** What is known about new versions of the app: the newest one, when GitHub last answered, and the one whose notice was closed. */
export const readUpdate = (db: SQLiteDatabase) => ({ newest: read(db, 'newest'), checked: read(db, 'checked'), hidden: read(db, 'hidden') });
export const writeUpdate = (db: SQLiteDatabase, values: { newest: number; checked: number } | { hidden: number }) => writeAll(db, values);

type Setting = 'size' | 'look' | 'back' | 'updates' | 'clear' | 'goldSeen';
/** Settings are small numbers. A missing or strange one becomes the default. */
export function readSetting(db: SQLiteDatabase, key: Setting, choices: number, normal: number) {
  const value = read(db, key);
  return value !== undefined && Number.isInteger(value) && value >= 0 && value < choices ? value : normal;
}
export const writeSetting = (db: SQLiteDatabase, key: Setting, value: number) => write(db, key, value);

/** Everything the verse widget looks like, as one number. */
const verseStyle = (db: SQLiteDatabase) => (['look', 'back', 'size', 'clear'] as const).reduce((sum, key) => sum * 10 + (read(db, key) ?? 9), 0);
export const noteVerseDrawn = (db: SQLiteDatabase) => write(db, 'widgetStyle', verseStyle(db));
/** Drawing the verse widget is a lot of work for the phone. It is only needed when its hour is over or a setting changed. */
export function verseWidgetDue(db: SQLiteDatabase, now = Date.now()) {
  const at = read(db, 'widgetAt');
  return at === undefined || Math.abs(now - at) >= HOUR || read(db, 'widgetStyle') !== verseStyle(db);
}

export type Range = { first: number; last: number };
export const savedKey = (v: Range) => `${v.first}-${v.last}`;
/** Newest first. */
export const readSaved = (db: SQLiteDatabase) => db.getAllSync<Range>('SELECT first, last FROM saved ORDER BY at DESC, first');
export function setSaved(db: SQLiteDatabase, verse: Range, saved: boolean) {
  return saved
    ? db.runAsync('INSERT OR IGNORE INTO saved VALUES (?, ?, ?)', verse.first, verse.last, Date.now())
    : db.runAsync('DELETE FROM saved WHERE first = ? AND last = ?', verse.first, verse.last);
}
