import type { SQLiteDatabase } from 'expo-sqlite';

/** Everything that belongs to the person. A file of its own, so a new Bible file can never delete it. */
export function prepareUser(db: SQLiteDatabase) {
  db.execSync(`
    PRAGMA journal_mode = WAL;
    CREATE TABLE IF NOT EXISTS saved (first INTEGER NOT NULL, last INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (first, last));
    CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value INTEGER NOT NULL);`);
}
const read = (db: SQLiteDatabase, key: string) => db.getFirstSync<{ value: number }>('SELECT value FROM state WHERE key = ?', key)?.value;
const write = (db: SQLiteDatabase, key: string, value: number) => db.runAsync('INSERT OR REPLACE INTO state VALUES (?, ?)', key, value);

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
export const writeLastChapter = (db: SQLiteDatabase, chapter: number) => write(db, 'chapter', chapter);

/** The verse at which scrolling through the whole Bible stopped. A verse number, so it fits every Bible file. */
export const readScroll = (db: SQLiteDatabase) => read(db, 'scroll');
export const writeScroll = (db: SQLiteDatabase, verse: number) => write(db, 'scroll', verse);

/** Settings are small numbers. A missing or strange one becomes the default. */
export function readSetting(db: SQLiteDatabase, key: 'size' | 'look' | 'back', choices: number, normal: number) {
  const value = read(db, key);
  return value !== undefined && Number.isInteger(value) && value >= 0 && value < choices ? value : normal;
}
export const writeSetting = (db: SQLiteDatabase, key: 'size' | 'look' | 'back', value: number) => write(db, key, value);

export type Range = { first: number; last: number };
export const savedKey = (v: Range) => `${v.first}-${v.last}`;
/** Newest first. */
export const readSaved = (db: SQLiteDatabase) => db.getAllSync<Range>('SELECT first, last FROM saved ORDER BY at DESC, first');
export function setSaved(db: SQLiteDatabase, verse: Range, saved: boolean) {
  return saved
    ? db.runAsync('INSERT OR IGNORE INTO saved VALUES (?, ?, ?)', verse.first, verse.last, Date.now())
    : db.runAsync('DELETE FROM saved WHERE first = ? AND last = ?', verse.first, verse.last);
}
