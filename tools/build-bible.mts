/**
 * Turns the Berean Standard Bible (public domain) into the database the app ships with.
 *   node tools/build-bible.mts [--offline]
 * Stops with an error when anything in the text is not as expected.
 */
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { DatabaseSync } from 'node:sqlite';
import { BOOKS, verseId } from './books.mts';

const SOURCE = 'https://bereanbible.com/bsb.txt', CACHE = '.cache/src/bsb.txt';
const fail = (why: string): never => { throw new Error(why); };

if (!process.argv.includes('--offline') || !existsSync(CACHE)) {
  const answer = await fetch(SOURCE);
  if (!answer.ok) fail(`${SOURCE}: ${answer.status}`);
  mkdirSync('.cache/src', { recursive: true });
  writeFileSync(CACHE, Buffer.from(await answer.arrayBuffer()));
}
const USFM = '.cache/src/bsb_usfm.zip';
if (!process.argv.includes('--offline') || !existsSync(USFM)) {
  const answer = await fetch('https://bereanbible.com/bsb_usfm.zip');
  if (!answer.ok) fail(`bsb_usfm.zip: ${answer.status}`);
  writeFileSync(USFM, Buffer.from(await answer.arrayBuffer()));
}
const raw = readFileSync(CACHE, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/);
if (!raw[1].includes('dedicated to the public domain')) fail('The source no longer says that it is in the public domain. Check the licence first.');

const number = new Map(BOOKS.map(([, name], i) => [name, i + 1]));
const verses = new Map<number, string | null>();
let last = 0;
for (const line of raw.slice(3).filter(Boolean)) {
  const m = /^(.+) (\d+):(\d+)\t(.*)$/.exec(line) ?? fail('Unexpected line: ' + line);
  const id = verseId(number.get(m[1]) ?? fail('Unknown book: ' + m[1]), +m[2], +m[3]);
  if (id <= last) fail('Out of order: ' + line);
  verses.set(last = id, m[4].trim() || null);
}
BOOKS.forEach(([, name, chapters], i) => {
  for (let c = 1; c <= chapters; c++) {
    let v = 0;
    while (verses.has(verseId(i + 1, c, v + 1))) v++;
    if (!v) fail(`${name} ${c} is missing`);
  }
});
const empty = [...verses.values()].filter(t => t === null).length;
// 16 verse numbers are left out of this translation on purpose, because the oldest manuscripts lack them.
if (verses.size !== 31102 || empty !== 16) fail(`Expected 31102 verses with 16 left out, got ${verses.size} with ${empty}`);

// The plain text puts the heading of a psalm ("A Psalm of David.") in front of verse 1. The USFM edition marks it with \\d.
const headings = new Map<number, string>();
const psalms = execFileSync('unzip', ['-p', USFM, 'PSA.usfm'], { encoding: 'utf8', maxBuffer: 1e8 });
for (const part of psalms.split(/^\\c /m).slice(1)) {
  const chapter = parseInt(part);
  const plain = (s: string) => s.replace(/\\f .*?\\f\*/g, '').replace(/\\ref (.*?)\|.*?\\ref\*/g, '$1').replace(/\\\+?\w+\*?/g, '').replace(/\s+/g, ' ').trim();
  const heading = plain(/^\\d \\v 1 (.*)$/m.exec(part)?.[1] ?? '');
  if (!heading) continue;
  const id = verseId(19, chapter, 1), text = verses.get(id)!;
  if (!text.startsWith(heading + ' ')) fail(`Heading of psalm ${chapter} not found: "${heading}" in "${text.slice(0, 120)}"`);
  headings.set(id, heading);
  verses.set(id, text.slice(heading.length + 1));
}

// 116 psalms have a heading in this translation's Hebrew source.
if (headings.size !== 116) fail(`Expected 116 psalm headings, got ${headings.size}`);

const feed: [number, number][] = [], seen = new Set<number>();
for (const line of readFileSync('data/feed.txt', 'utf8').split('\n')) {
  if (!line.trim() || line.startsWith('#')) continue;
  const [code, ...refs] = line.trim().split(/\s+/);
  const book = BOOKS.findIndex(b => b[0] === code) + 1 || fail('Unknown code in the feed: ' + code);
  for (const ref of refs) {
    const m = /^(\d+):(\d+)(?:-(\d+))?$/.exec(ref) ?? fail(`Bad reference: ${code} ${ref}`);
    const from = verseId(book, +m[1], +m[2]), to = m[3] ? verseId(book, +m[1], +m[3]) : from;
    if (to < from) fail(`Backwards: ${code} ${ref}`);
    for (let id = from; id <= to; id++) {
      if (!verses.get(id)) fail(`No such verse: ${code} ${ref}`);
      if (seen.has(id)) fail(`Twice in the feed: ${code} ${ref}`);
      seen.add(id);
    }
    feed.push([from, to]);
  }
}

mkdirSync('assets/bible', { recursive: true });
for (const old of readdirSync('assets/bible')) rmSync('assets/bible/' + old);
const file = 'assets/bible/bsb.db', db = new DatabaseSync(file);
db.exec(`
  PRAGMA page_size = 4096; PRAGMA journal_mode = DELETE;
  CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL) WITHOUT ROWID;
  CREATE TABLE books (id INTEGER PRIMARY KEY, code TEXT NOT NULL, name TEXT NOT NULL, chapters INTEGER NOT NULL);
  CREATE TABLE verses (id INTEGER PRIMARY KEY, text TEXT);
  CREATE TABLE headings (id INTEGER PRIMARY KEY, text TEXT NOT NULL);
  CREATE TABLE feed (first INTEGER PRIMARY KEY, last INTEGER NOT NULL);
  CREATE VIRTUAL TABLE search USING fts5(text, content='verses', content_rowid='id', tokenize='porter unicode61 remove_diacritics 2');
  BEGIN;`);
const meta = db.prepare('INSERT INTO meta VALUES (?, ?)');
meta.run('code', 'BSB'); meta.run('name', 'Berean Standard Bible'); meta.run('language', 'en');
const book = db.prepare('INSERT INTO books VALUES (?, ?, ?, ?)');
BOOKS.forEach(([code, name, chapters], i) => book.run(i + 1, code, name, chapters));
const verse = db.prepare('INSERT INTO verses VALUES (?, ?)');
for (const [id, text] of verses) verse.run(id, text);
const above = db.prepare('INSERT INTO headings VALUES (?, ?)');
for (const [id, text] of headings) above.run(id, text);
const pick = db.prepare('INSERT INTO feed VALUES (?, ?)');
for (const [a, b] of feed.sort((x, y) => x[0] - y[0])) pick.run(a, b);
db.exec(`COMMIT; INSERT INTO search(search) VALUES ('rebuild'); INSERT INTO search(search) VALUES ('optimize'); VACUUM;`);
db.close();

// The name changes with the content, so the app never keeps using an outdated copy.
const hash = createHash('sha256').update(readFileSync(CACHE)).update(JSON.stringify([feed, [...headings], 1])).digest('hex').slice(0, 10);
writeFileSync('src/db/bibleFile.ts', `// Written by tools/build-bible.mts. Do not edit.\nexport const BIBLE_NAME = 'bible-bsb-${hash}.db';\nexport const BIBLE_ASSET: number = require('../../assets/bible/bsb.db');\n`);
console.log(`${verses.size} verses, ${empty} left out on purpose, ${headings.size} psalm headings, ${feed.length} in the feed, ${(readFileSync(file).length / 1e6).toFixed(1)} MB`);
