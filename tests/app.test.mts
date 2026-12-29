import assert from 'node:assert/strict';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';
import { test } from 'node:test';
import { closeQuotes, fit, fitBetween, fits, LINE, textArea } from '../src/feed/fit.ts';
import { AHEAD, BEHIND, release, speedOf, SPRING, windowAt } from '../src/feed/pager.ts';
import { BLACK, DARK, GOLD, GOLDBLACK, LIGHT } from '../src/ui/theme.ts';
import { BLACKOUT, GILDED, GILDED_BLACK, sceneAt, SCENES } from '../src/feed/scenes.ts';
import { BACKS, createChooser, NAMES, pictureOf, sink, storiesFor, storiesOfBook, storiesOfChapter } from '../src/feed/choose.ts';
import { createOrder } from '../src/feed/shuffle.ts';
import { findPlace, toSearch } from '../src/db/query.ts';
import { noteVerseDrawn, verseWidgetDue, clearEverything, clearReading, clearSaved, noteFinished, pageSeen, prepareUser, readFinished, waitingPage, readLastChapter, readPlace, readSaved, readScroll, readLastPlace, countChapter, readProgress, readSetting, readUpdate, readWidgetPlace, savedKey, setSaved, writePosition, writeReading, writeScroll, writeSetting, writeUpdate } from '../src/db/user.ts';
import { CLOSE, createPages, MOST, OPEN, readBooks, readChapter, readFeed, readText, search } from '../src/db/bible.ts';
import { bookLevel, chapterLevel, createReader, finished } from '../src/progress.ts';
import { askForUpdate, isDue, newerThan, versionName, versionNumber } from '../src/update.ts';
import { lineOf, placesIn, progressOf, verseFor } from '../src/widget/words.ts';
import { font } from '../tools/font.mts';

/** Gives Node's own SQLite the few functions of expo-sqlite that the app uses. */
function expo(db: DatabaseSync): any {
  return { execSync: (q: string) => db.exec(q), getAllSync: (q: string, ...a: any[]) => db.prepare(q).all(...a), getFirstSync: (q: string, ...a: any[]) => db.prepare(q).get(...a) ?? null,
    runSync: (q: string, ...a: any[]) => db.prepare(q).run(...a), getAllAsync: async (q: string, ...a: any[]) => db.prepare(q).all(...a), getFirstAsync: async (q: string, ...a: any[]) => db.prepare(q).get(...a) ?? null, runAsync: async (q: string, ...a: any[]) => db.prepare(q).run(...a) };
}
const bible = new DatabaseSync('assets/bible/bsb.db', { readOnly: true }), feed = readFeed(expo(bible));

test('the Bible is complete and equals the source, letter by letter', () => {
  const rows = bible.prepare("SELECT b.name || ' ' || (v.id / 1000 % 1000) || ':' || (v.id % 1000) AS ref, h.text AS heading, v.text AS text FROM verses v JOIN books b ON b.id = v.id / 1000000 LEFT JOIN headings h ON h.id = v.id ORDER BY v.id").all() as any[];
  const source = readFileSync('.cache/src/bsb.txt', 'utf8').split(/\r?\n/).slice(3).filter(Boolean);
  assert.equal(rows.length, 31102);
  rows.forEach((r, i) => assert.equal(`${r.ref}\t${r.heading ? r.heading + ' ' : ''}${r.text ?? ''}`, source[i].trimEnd() + (r.text ? '' : '\t')));
  assert.equal((bible.prepare('SELECT count(*) AS n FROM books').get() as any).n, 66);
});
test('search finds words, also in another form', () => {
  const find = (q: string) => (bible.prepare('SELECT rowid AS id FROM search WHERE search MATCH ? ORDER BY rank').all(q) as any[]).map(r => r.id);
  assert.ok(find('shepherd want').includes(19023001));
  assert.ok(find('loving').includes(43003016));
});
test('every round shows each verse once and does not open with recent ones', () => {
  for (const size of [1, 2, 5, 40, feed.length]) for (const seed of [0, 1, 987654321]) {
    const order = createOrder(size, seed), round = (r: number) => Array.from({ length: size }, (_, i) => order(r * size + i));
    for (let r = 0; r < 5; r++) assert.equal(new Set(round(r)).size, size);
    const guard = Math.min(50, Math.floor(size / 4));
    for (let r = 1; r < 5; r++) { const before = new Set(round(r - 1).slice(size - guard)); for (const v of round(r).slice(0, guard)) assert.ok(!before.has(v), `size ${size} seed ${seed} round ${r}`); }
  }
});
test('the same seed gives the same order, another seed another one', () => {
  const list = (seed: number) => Array.from({ length: 100 }, (_, i) => createOrder(feed.length, seed)(i));
  assert.deepEqual(list(5), list(5));
  assert.notDeepEqual(list(5), list(6));
});
test('every verse of the feed fits on small and large phones, also with large text', () => {
  const lora = font('node_modules/@expo-google-fonts/lora/500Medium/Lora_500Medium.ttf'), tight: string[] = [];
  for (const [width, height, top] of [[320, 568, 24], [360, 640, 24], [393, 852, 40], [412, 915, 40], [800, 1280, 24]]) for (const scale of [0.85, 1, 1.3, 2]) for (const v of feed) {
    const area = textArea(width, height, top), room = area.height, size = fit(v.text, area.width, room, scale);
    const used = lora.lines(v.text, size, area.width) * Math.round(size * LINE);
    if (used > room + size * 0.5) tight.push(`${v.reference} on ${width}x${height}, size ${size}: ${used} of ${Math.round(room)}`);
    assert.ok(size >= (width < 360 ? 14 : 16), `${v.reference} on ${width}x${height}: size ${size}`);
  }
  assert.deepEqual(tight, []);
});
test('text is readable on every background', () => {
  const light = (hex: string) => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255).map(c => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)).reduce((s, c, i) => s + c * [0.2126, 0.7152, 0.0722][i], 0);
  const contrast = (a: string, b: string) => { const [x, y] = [light(a), light(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  [...SCENES, ...BLACKOUT, ...GILDED, ...GILDED_BLACK].forEach((s, i) => { for (const sky of s.sky) for (const ink of [s.ink, s.soft]) assert.ok(contrast(sky, ink) >= 4.5, `scene ${i} ${sky} ${ink} ${contrast(sky, ink).toFixed(2)}`); });
  for (const [name, c] of Object.entries({ LIGHT, DARK, BLACK, GOLD, GOLDBLACK })) for (const back of ['paper', 'card', 'tint'] as const) for (const ink of ['ink', 'soft', 'accent'] as const) assert.ok(contrast(c[back], c[ink]) >= 4.5, `${name} ${ink} on ${back} ${contrast(c[back], c[ink]).toFixed(2)}`);
  for (const c of [LIGHT, DARK, BLACK, GOLD, GOLDBLACK]) for (const ink of ['ink', 'accent'] as const) assert.ok(contrast(c.chosen, c[ink]) >= 4.4, `chosen ${ink} ${contrast(c.chosen, c[ink]).toFixed(2)}`);
  for (const c of [LIGHT, DARK, BLACK, GOLD, GOLDBLACK]) { assert.ok(contrast(c.gold, c.goldInk) >= 7); assert.ok(contrast(c.read, c.readInk) >= 4.5); }
  for (let p = 0; p < 50; p++) assert.equal(new Set(Array.from({ length: 6 }, (_, i) => sceneAt(p + i, 'gold'))).size, 6);
});
test('ten verses in a row have ten different backgrounds', () => {
  for (let p = 0; p < 50; p++) assert.equal(new Set(Array.from({ length: 10 }, (_, i) => sceneAt(p + i))).size, 10);
  for (const mood of ['dark', 'black'] as const) for (let p = 0; p < 50; p++) { const night = Array.from({ length: 6 }, (_, i) => sceneAt(p + i, mood)); assert.equal(new Set(night).size, 6); assert.ok(night.every(s => s.ink === '#FFF9EE')); }
});
test('the pictures suit the verses, never repeat soon and stay the same when going back', () => {
  const text = (id: number) => feed.find(v => v.first === id)!.text, order = createOrder(feed.length, 7), at = (p: number) => feed[order(p)];
  assert.ok(storiesFor(text(19023001)).includes('flock')); assert.ok(storiesFor(text(19119105)).includes('lamp')); assert.ok(storiesFor(text(43003016)).includes('cross'));
  assert.deepEqual(storiesFor('The warden parked his car'), []);
  for (const [verse, name] of [[1001001, 'gen-light'], [1007001, 'ark'], [2014021, 'sea'], [9017045, '1sa-goliath'], [27006022, 'dan-lionsden'], [32001017, 'whale'], [42002007, 'star'], [42015020, 'luk-prodigal'], [43019018, 'cross'], [43020001, 'tomb'], [66021004, 'rev-newjerusalem']] as const) assert.ok(storiesOfChapter(verse).includes(name), name);
  const story = createChooser(at), list = Array.from({ length: 2400 }, (_, p) => story(p)), again = createChooser(at);
  for (let p = 2399; p >= 0; p -= 7) assert.equal(again(p), list[p]);
  list.forEach((s, p) => { for (let d = 1; d <= 3; d++) if (p >= d) assert.notEqual(s, list[p - d], `place ${p}`); });
  const own = list.filter((s, p) => storiesOfBook(Math.floor(at(p).first / 1_000_000)).includes(s)).length;
  assert.ok(own / 2400 > 0.9, `${own} from the book of their verse`);
});
test('every book has its own pictures, larger books more, and every picture is shown', () => {
  const size = (b: number) => bookSizes[b], bookSizes = Object.fromEntries((bible.prepare('SELECT id / 1000000 AS b, count(*) AS n FROM verses GROUP BY b').all() as any[]).map(r => [r.b, r.n]));
  for (let b = 1; b <= 66; b++) { const n = storiesOfBook(b).length; assert.ok(n >= (size(b) > 1000 ? 7 : size(b) > 600 ? 5 : size(b) > 50 ? 3 : 2), `book ${b}: ${n}`); }
  const pages = createPages(app, books), story = createChooser(p => (p < pages.total ? pages.verseAt(p) : undefined), true), shown = new Set<string>();
  for (let p = 0; p < pages.total; p++) shown.add(story(p));
  assert.deepEqual(NAMES.filter(n => !shown.has(n)), []);
  const place = pages.placeOf(8002001); for (let d = 0; d < 20; d++) assert.ok(['wheat', 'rut-glean'].includes(story(place + d)));
  const goliath = pages.placeOf(9017001); for (let d = 0; d < 50; d++) assert.equal(story(goliath + d), '1sa-goliath');
});
test('every picture is in the app and listed', () => {
  const listed = readFileSync('src/feed/pictures.ts', 'utf8'), used = new Set<string>(['grain.webp']), files = new Set(readdirSync('assets/backgrounds').filter(f => !f.startsWith('clear-')));
  assert.equal(new Set(NAMES).size, NAMES.length);
  for (const back of BACKS) if (back !== 'hills') for (const n of NAMES) for (const mood of ['all', 'dark', 'black'] as const) { const { key } = pictureOf(back, n, mood); used.add(`${key}.webp`); assert.ok(files.has(`${key}.webp`), key); assert.ok(listed.includes(`'${key}'`), key); }
  assert.deepEqual([...files].sort(), [...used].sort());
});
test('verses stay above the figures on every screen', () => {
  for (const [w, h] of [[320, 490], [360, 560], [393, 780], [412, 840], [800, 1200]]) { const top = h + sink(w, h) - (w * 73) / 120; assert.ok(top >= h * 0.685 - 1, `${w}x${h}`); assert.ok(sink(w, h) < w * 0.2); }
});
test('quotation marks are closed on a card', () => {
  assert.equal(closeQuotes('He said, “Go'), 'He said, “Go”');
  assert.equal(closeQuotes('go.”'), '“go.”');
  for (const v of feed) assert.equal(v.text.split('“').length, v.text.split('”').length, v.reference);
});
test('place and saved verses survive a restart and are independent of the Bible file', async () => {
  const db = expo(new DatabaseSync(':memory:'));
  prepareUser(db);
  const place = readPlace(db);
  assert.equal(place.position, 0);
  await writePosition(db, 712); await setSaved(db, feed[3], true); await setSaved(db, feed[4], true); await setSaved(db, feed[4], false); await setSaved(db, feed[3], true);
  prepareUser(db);
  assert.deepEqual(readPlace(db), { seed: place.seed, position: 712 });
  assert.deepEqual(readSaved(db).map(savedKey), [savedKey(feed[3])]);
  assert.equal(readLastChapter(db), undefined);
  await writeReading(db, 43003016);
  assert.equal(readLastChapter(db), 43003);
  assert.equal(readScroll(db), undefined); await writeScroll(db, 1003004); assert.equal(readScroll(db), 1003004); assert.equal(readPlace(db).position, 712);
  assert.equal(readSetting(db, 'size', 5, 1), 1);
  await writeSetting(db, 'size', 4); await writeSetting(db, 'look', 2);
  assert.equal(readSetting(db, 'size', 5, 1), 4); assert.equal(readSetting(db, 'look', 3, 0), 2); assert.equal(readSetting(db, 'back', 3, 0), 0);
  assert.equal(readSetting(db, 'size', 3, 1), 1);
});

const app = expo(bible), books = readBooks(app);
test('places are understood the way people write them', () => {
  const place = (s: string) => { const p = findPlace(s, books); return p && `${p.book.name} ${p.chapter}${p.verse ? ':' + p.verse : ''}`; };
  const cases: Record<string, string | undefined> = { 'John 3:16': 'John 3:16', ' john 3 ': 'John 3', 'ps 23': 'Psalm 23', 'Psalms 119:105': 'Psalm 119:105', '1 cor 13,4': '1 Corinthians 13:4', '1cor 13:4-7': '1 Corinthians 13:4', 'II': undefined, 'Song of Songs 2': 'Song of Solomon 2',
    'jude 24': 'Jude 1:24', 'Phil 4:13': 'Philippians 4:13', 'rev. 21.4': 'Revelation 21:4', 'gen 51': undefined, 'love 3': undefined, 'love': undefined, 'is': undefined, 'am': undefined, 'song': undefined, 'Romans': 'Romans 1', '3 john 4': '3 John 1:4', '': undefined, '3:16': undefined };
  for (const [input, expected] of Object.entries(cases)) assert.equal(place(input), expected, input);
  for (const b of books) assert.equal(place(`${b.name} 1:1`), `${b.name} 1:1`);
});
test('search takes anything people type', async () => {
  const ids = async (s: string) => (await search(app, s)).hits.map(h => h.id);
  assert.ok((await ids('shepherd want')).includes(19023001));
  assert.ok((await ids('Lord\'s hous')).length > 0);
  for (const part of ['lovin', 'righteousnes', 'forgivene', 'mercie', 'shephe']) assert.ok((await ids(part)).length > 0, part);
  assert.ok((await ids('shephe')).includes(19023001));
  assert.deepEqual(await ids('zzzz'), []);
  for (const nasty of ['"', "' OR 1=1", 'NOT', 'a AND', '(((', '*', 'text:love', 'love*', '-', '“love”', 'é', '🙂', 'NEAR(a b)']) await search(app, nasty);
  assert.equal(toSearch('* " ('), '');
  const love = await search(app, 'love');
  assert.equal(love.hits.length, MOST); assert.ok(love.total > MOST);
  for (const h of love.hits) assert.equal(h.text.replaceAll(OPEN, '').replaceAll(CLOSE, ''), readText(app, h.id, h.id));
});
test('every chapter can be read', () => {
  let verses = 0, headings = 0;
  for (const b of books) for (let c = 1; c <= b.chapters; c++) { const lines = readChapter(app, b.id, c); assert.ok(lines.length); assert.equal(lines[0].id % 1000, 1); verses += lines.length; headings += lines.filter(l => l.heading).length; }
  assert.equal(verses, 31102); assert.equal(headings, 116);
});
test('a released page goes one page at most and never shoots past it', () => {
  const H = 780, go = (offset: number, speed: number, from = 5, pages = 100) => release(from, offset * H, speed, H, pages);
  assert.equal(go(5.1, 900).page, 6); assert.equal(go(4.9, -900).page, 4); assert.equal(go(5.1, 0).page, 5); assert.equal(go(5.5, 0).page, 6); assert.equal(go(4.5, 100).page, 4);
  assert.equal(go(5.6, 9000).page, 6); assert.equal(go(5.3, -900).page, 4); assert.equal(go(0.1, -900, 0).page, 0); assert.equal(go(99, 900, 99).page, 99);
  assert.equal(go(5.3, 0).page, 6); assert.equal(go(5.2, 0).page, 5); assert.equal(go(4.7, 0).page, 4);
  assert.equal(go(5.15, speedOf(0, 0.15 * H, 180)).page, 6); assert.equal(go(4.85, speedOf(0, -0.15 * H, 180)).page, 4); // a quick swipe without a reported speed
  assert.equal(speedOf(0, 120, 900), 0); assert.equal(speedOf(-800, 120, 100), -800); assert.equal(speedOf(0, 5, 0), 0);
  assert.equal(go(4.8, 3000, 5).page, 6); // the next flick before the last page has come to rest
  for (const [offset, speed] of [[5.05, 300], [5.1, 2000], [5.3, 6000], [5.9, 9000], [5.2, 0]]) {
    const { page, velocity } = go(offset, speed), end = page * H;
    let y = offset * H, v = velocity, t = 0, last = Math.abs(end - y);
    for (; t < 2 && last > 0.5; t += 0.001) { v += (SPRING.stiffness * (end - y) - SPRING.damping * v) * 0.001; y += v * 0.001; assert.ok(Math.abs(end - y) <= last + 0.01, `${offset} ${speed}: moves away`); assert.ok((end - y) * (end - offset * H) >= -0.5, 'shoots past'); last = Math.abs(end - y); }
    assert.ok(t > 0.1 && t < 0.75, `${offset} ${speed}: ${t.toFixed(2)} s`);
  }
});
test('no verse of the feed is said twice in the same words', () => {
  const said = new Map<string, string>(), twice: string[] = [];
  for (const v of feed) { const words = v.text.toLowerCase().replace(/[^\p{L} ]/gu, ''); if (said.has(words)) twice.push(`${said.get(words)} = ${v.reference}`); said.set(words, v.reference); }
  assert.deepEqual(twice, []);
  assert.ok(feed.length > 2000);
});

test('scrolling goes through the whole Bible in order and every verse fits', () => {
  const pages = createPages(app, books), all = Array.from({ length: pages.total }, (_, p) => pages.verseAt(p));
  assert.equal(pages.total, 31102 - 16);
  all.forEach((v, p) => { assert.ok(v.text.length > 0, v.reference); if (p) assert.ok(v.first > all[p - 1].first); });
  assert.equal(all[0].reference, 'Genesis 1:1'); assert.equal(all.at(-1)!.reference, 'Revelation 22:21');
  assert.equal(pages.verseAt(5), all[5]);
  const at = (id: number) => pages.verseAt(pages.placeOf(id));
  for (const id of [1001001, 19023001, 43003016, 66022021]) assert.equal(at(id).first, id);
  assert.match(at(19023001).text, /^A Psalm of David\. The LORD is my shepherd/);
  assert.equal(at(40017021).reference, 'Matthew 17:22'); assert.equal(at(1).first, 1001001); assert.equal(at(99999999).first, 66022021);
  const lora = font('node_modules/@expo-google-fonts/lora/500Medium/Lora_500Medium.ttf'), long = all.toSorted((a, b) => b.text.length - a.text.length).slice(0, 400), tight: string[] = [];
  for (const [width, height, top] of [[320, 568, 24], [360, 640, 24], [393, 852, 40], [412, 915, 40]]) for (const scale of [1, 2]) for (const v of long) {
    const area = textArea(width, height, top + 36), size = fit(v.text, area.width, area.height, scale), used = lora.lines(v.text, size, area.width) * Math.round(size * LINE);
    if (used > area.height + size * 0.5) tight.push(`${v.reference} on ${width}x${height}: ${used} of ${Math.round(area.height)}`);
  }
  assert.deepEqual(tight, []);
});
test('the list of places never runs out while there are verses', () => {
  assert.deepEqual(windowAt(0, 31086), { first: 0, end: AHEAD }); assert.deepEqual(windowAt(31085, 31086), { first: 31085 - BEHIND, end: 31086 });
  for (let place = 31085, steps = 0; place > 0; steps++) { const w = windowAt(place, 31086); assert.ok(w.first < place && w.end > place && steps < 400); place = w.first; }
});

test('continuing goes to where the person was last, reading or scrolling', async () => {
  const db = expo(new DatabaseSync(':memory:'));
  prepareUser(db);
  assert.equal(readLastPlace(db), undefined);
  // What 2.0.0 left behind: no word about which came last.
  await db.runAsync("INSERT INTO state VALUES ('scroll', 1003004)");
  assert.deepEqual(readLastPlace(db), { scrolling: true, verse: 1003004 });
  await db.runAsync("INSERT INTO state VALUES ('chapter', 43003)");
  assert.deepEqual(readLastPlace(db), { scrolling: false, verse: 43003001 });
  await writeReading(db, 19023004); assert.deepEqual(readLastPlace(db), { scrolling: false, verse: 19023004 });
  await writeScroll(db, 66001002); assert.deepEqual(readLastPlace(db), { scrolling: true, verse: 66001002 });
  await writeReading(db, 19023005); prepareUser(db); assert.deepEqual(readLastPlace(db), { scrolling: false, verse: 19023005 });
  assert.equal(readScroll(db), 66001002);
});
test('chapters are counted and colour their squares and books', async () => {
  const db = expo(new DatabaseSync(':memory:')), now = Date.now();
  prepareUser(db);
  await countChapter(db, 43003, now); await countChapter(db, 43003, now + 59_000);
  assert.deepEqual([...readProgress(db)], [[43003, 1]]);
  await countChapter(db, 43003, now + 60_000); await countChapter(db, 1001, now);
  prepareUser(db);
  assert.equal(readProgress(db).get(43003), 2); assert.equal(readProgress(db).get(1001), 1);
  // Read from the beginning, it counts at once.
  for (let i = 1; i <= 3; i++) { await countChapter(db, 65001, now + i * 10_000, true); assert.equal(readProgress(db).get(65001), i); assert.equal(chapterLevel(i), i === 3 ? 2 : 1); }
  await countChapter(db, 65001, now + 35_000); assert.equal(bookLevel([readProgress(db).get(65001)!]), 2); assert.equal(readProgress(db).get(65001), 3);
  // A clock that was set back does not stop the counting.
  await countChapter(db, 43003, now - 9e9); assert.equal(readProgress(db).get(43003), 3);
  assert.deepEqual([0, 1, 2, 3, 9].map(chapterLevel), [0, 1, 1, 2, 2]);
  assert.deepEqual([[0], [1], [2], [3], [1, 0, 5], [1, 1, 9], [3, 2, 3], [3, 3, 4]].map(bookLevel), [0, 1, 1, 2, 0, 1, 1, 2]);
});
test('swiping past the last verse finishes a chapter, starting there or going back does not', () => {
  const pages = createPages(app, books), chapter = (p: number) => Math.floor(pages.verseAt(p).first / 1000), end = pages.placeOf(1001031), go = (a: number, b: number) => finished(a, b, pages.total, chapter);
  assert.deepEqual(go(end - 1, end), [1001]); assert.deepEqual(go(end - 2, end + 1), [1001]);
  assert.deepEqual(go(end, end), []); assert.deepEqual(go(end, end + 1), []); assert.deepEqual(go(end + 1, end), []); assert.deepEqual(go(0, end), []);
  assert.deepEqual(go(pages.total - 2, pages.total - 1), [66022]);
  const all = new Set<number>(); for (let p = 1; p < pages.total; p++) for (const c of go(p - 1, p)) all.add(c);
  assert.equal(all.size, 1189);
});
test('a chapter counts again after going back to its beginning, not after going back and forth at its end', () => {
  const pages = createPages(app, books), chapter = (p: number) => Math.floor(pages.verseAt(p).first / 1000), start = pages.placeOf(64001001), end = pages.placeOf(65001001) - 1;
  const swipe = (pass: ReturnType<typeof createReader>, from: number, to: number) => { const out: string[] = []; for (let p = from; p !== to;) { const next = p + Math.sign(to - p); for (const f of pass(p, next)) out.push(`${f.chapter}${f.whole ? '' : ' end only'}`); p = next; } return out; };
  const three = createReader(start, pages.total, chapter);
  for (let i = 0; i < 3; i++) { assert.deepEqual(swipe(three, start, end), ['64001']); assert.deepEqual(swipe(three, end, start), []); }
  const edge = createReader(end - 3, pages.total, chapter);
  assert.deepEqual(swipe(edge, end - 3, end + 1), ['64001 end only']); for (let i = 0; i < 5; i++) { assert.deepEqual(swipe(edge, end + 1, end - 2), []); assert.deepEqual(swipe(edge, end - 2, end + 1), []); }
  assert.deepEqual(swipe(edge, end + 1, start), []); assert.deepEqual(swipe(edge, start, end + 1), ['64001']);
  // Coming from the chapter before, also with quick swipes, and through the shortest chapter.
  const psalm = pages.placeOf(19117001), pass = createReader(psalm - 1, pages.total, chapter); assert.deepEqual(pass(psalm - 1, psalm + 2), [{ chapter: 19117, whole: true }]); assert.deepEqual(pass(psalm + 2, psalm + 1), []); assert.deepEqual(pass(psalm + 1, psalm + 2), []);
  const all = createReader(0, pages.total, chapter); assert.equal(swipe(all, 0, pages.total - 1).filter(c => !c.includes('end')).length, 1189);
});
test('a new version is noticed, a strange answer or no internet changes nothing', async () => {
  const db = expo(new DatabaseSync(':memory:')), answer = (tag_name: unknown, ok = true) => (async () => ({ ok, json: async () => ({ tag_name }) })) as any;
  prepareUser(db);
  assert.equal(versionNumber('v2.1.0'), 2001000); assert.equal(versionName(2010003), '2.10.3'); assert.ok(versionNumber('2.10.0')! > versionNumber('2.9.9')!);
  assert.equal(newerThan('2.1.0', db), undefined);
  for (const bad of ['v3', 'nightly', '', null, undefined, 7, 'v3.0.0-beta', {}]) assert.equal(await askForUpdate(db, 5, answer(bad)), false);
  assert.equal(await askForUpdate(db, 5, answer('v9.0.0', false)), false);
  assert.equal(await askForUpdate(db, 5, (async () => { throw new Error('offline'); }) as any), false);
  assert.equal(await askForUpdate(db, 5, (async () => ({ ok: true, json: async () => null })) as any), false);
  assert.deepEqual(readUpdate(db), { newest: undefined, checked: undefined, hidden: undefined });
  assert.equal(await askForUpdate(db, 1000, answer('v2.1.0')), true); assert.equal(newerThan('2.1.0', db), undefined); assert.equal(newerThan('2.2.0', db), undefined);
  await askForUpdate(db, 1000, answer('v2.2.0')); assert.deepEqual(newerThan('2.1.0', db), { number: 2002000, name: '2.2.0', hidden: false });
  await writeUpdate(db, { hidden: 2002000 }); assert.equal(newerThan('2.1.0', db)!.hidden, true);
  await askForUpdate(db, 1000, answer('v2.3.0')); assert.equal(newerThan('2.1.0', db)!.hidden, false); assert.equal(newerThan('2.3.0', db), undefined);
  const day = 86_400_000; assert.deepEqual([isDue(undefined, 0), isDue(0, day - 1), isDue(0, day), isDue(5 * day, 0)], [true, false, true, true]);
});

test('the widget moves on every hour and keeps its verse when it is only drawn again', () => {
  const db = expo(new DatabaseSync(':memory:')), hour = 3_600_000, start = 1.8e12; prepareUser(db);
  assert.equal(readWidgetPlace(db, start), 0); assert.equal(readWidgetPlace(db, start + 60_000), 0); assert.equal(readWidgetPlace(db, start + 44 * 60_000), 0);
  // Android is never exact, a little early still counts as an hour.
  assert.equal(readWidgetPlace(db, start + hour - 90_000), 1); assert.equal(readWidgetPlace(db, start + 2 * hour), 2); assert.equal(readWidgetPlace(db, start + 9 * hour), 3); assert.equal(readWidgetPlace(db, start), 4);
});
test('the verse widget is only drawn again when its hour is over or a setting changed', async () => {
  const db = expo(new DatabaseSync(':memory:')), now = Date.now(); prepareUser(db);
  assert.ok(verseWidgetDue(db, now)); readWidgetPlace(db, now); assert.ok(verseWidgetDue(db, now)); await noteVerseDrawn(db); assert.ok(!verseWidgetDue(db, now + 60_000)); assert.ok(verseWidgetDue(db, now + 46 * 60_000));
  for (const [key, value] of [['look', 5], ['back', 1], ['size', 3], ['clear', 1]] as const) { await writeSetting(db, key, value); assert.ok(verseWidgetDue(db, now), key); await noteVerseDrawn(db); assert.ok(!verseWidgetDue(db, now), key); }
  clearReading(db); assert.ok(verseWidgetDue(db, now)); await noteVerseDrawn(db); clearEverything(db); assert.ok(verseWidgetDue(db, now));
});
test('verses fit into widgets of every size and do not come again soon', () => {
  const lora = font('node_modules/@expo-google-fonts/lora/500Medium/Lora_500Medium.ttf');
  for (const [width, height] of [[180, 110], [250, 110], [350, 165], [410, 200], [350, 280], [350, 370], [410, 560]]) for (const scale of [0.85, 1, 2]) {
    const { text } = placesIn(width, height), seen = new Set<number>(), turns = width < 300 ? 25 : 60;
    for (let place = 0; place < turns; place++) {
      const { verse, size } = verseFor(feed, place, 7, width, height, scale);
      assert.ok(size >= 12);
      if (width > 180) { assert.ok(lora.lines(verse.text, size, text.width) * lineOf(size) <= text.height + 1, `${verse.reference} ${width}x${height}`); assert.ok(!seen.has(verse.first)); }
      seen.add(verse.first);
    }
  }
});
test('the quick check for widgets gives the same answer as the careful one', () => {
  let yes = 0, no = 0;
  for (const [width, height] of [[60, 40], [130, 74], [154, 144], [170.5, 150.25], [308, 180], [337, 420]]) for (const size of [12, 14, 19]) for (const { text } of feed) { const careful = fitBetween(text, width, height, size, size) !== undefined; assert.equal(fits(text, width, height, size), careful, `${width}x${height} ${size} ${text}`); if (careful) yes++; else no++; }
  assert.ok(yes > 5000 && no > 5000);
});
test('the progress widget counts right and finds a friendly word', () => {
  const all = (times: number) => new Map(books.flatMap(b => Array.from({ length: b.chapters }, (_, i) => [b.id * 1000 + i + 1, times] as [number, number]))), at = 43003005;
  const none = progressOf(books, new Map(), undefined, 0); assert.deepEqual([none.done, none.total, none.percent, none.book, none.rounds], [0, 1189, '0%', undefined, 0]); assert.match(none.line, /good start/);
  const one = progressOf(books, new Map([[43001, 4]]), at, 0); assert.deepEqual([one.done, one.percent, one.book], [1, 'under 1%', { name: 'John', done: 1, of: 21 }]);
  const most = all(1); most.delete(43021); const last = progressOf(books, most, at, 0); assert.deepEqual([last.done, last.percent], [1188, '99%']); assert.match(last.line, /Only one chapter to go/);
  const john = new Map(Array.from({ length: 18 }, (_, i) => [43001 + i, 1] as [number, number])); assert.equal(progressOf(books, john, at, 0).line, 'Only 3 chapters left in John.');
  john.set(43019, 1).set(43020, 1); assert.equal(progressOf(books, john, at, 0).line, 'One more chapter and John is finished.'); john.set(43021, 1); assert.match(progressOf(books, john, at, 0).line, /^You finished John/);
  const once = progressOf(books, all(1), at, 0); assert.deepEqual([once.rounds, once.done, once.percent], [1, 0, '0%']); assert.match(once.line, /whole Bible/);
  const second = all(1); second.set(1001, 2); assert.deepEqual([progressOf(books, second, at, 0).rounds, progressOf(books, second, at, 0).done], [1, 1]);
  const three = progressOf(books, all(3), at, 0); assert.deepEqual([three.rounds, three.done, three.percent], [3, 1189, '100%']); assert.match(three.line, /Three times/);
});

test('finishing the Bible is noticed once for every full reading, in any order', async () => {
  const db = expo(new DatabaseSync(':memory:')), all = books.flatMap(b => Array.from({ length: b.chapters }, (_, i) => b.id * 1000 + i + 1)), last = all[700]; prepareUser(db);
  let clock = 1e12; const read = async (c: number) => { await countChapter(db, c, clock += 60_000); noteFinished(db, all.length, clock); };
  for (const c of all.toReversed()) if (c !== last) await read(c);
  assert.deepEqual(readFinished(db), []); assert.equal(waitingPage(db), undefined);
  await read(last); const first = clock; assert.deepEqual(readFinished(db).map(f => [f.reading, f.at]), [[1, first]]); assert.equal(waitingPage(db), 1);
  pageSeen(db, 1); assert.equal(waitingPage(db), undefined); await read(last); assert.equal(waitingPage(db), undefined); assert.equal(readFinished(db).length, 1);
  for (const c of all) if (c !== last) await read(c); assert.equal(readFinished(db).length, 2); assert.equal(waitingPage(db), undefined);
  for (const c of all) await read(c); assert.deepEqual(readFinished(db).map(f => f.reading), [1, 2, 3]); assert.equal(waitingPage(db), 3); assert.equal(readFinished(db)[0].at, first);
  pageSeen(db, 3); for (const c of all) await read(c); assert.equal(readFinished(db).length, 3); assert.equal(waitingPage(db), undefined);
});
test('clearing deletes exactly what it says', async () => {
  const filled = async () => { const db = expo(new DatabaseSync(':memory:')); prepareUser(db); readPlace(db); await writePosition(db, 9); await countChapter(db, 1001); await db.runAsync('INSERT INTO finished VALUES (3, 5, 1)'); await setSaved(db, feed[3], true); await writeReading(db, 43003016); await writeScroll(db, 1001002); await writeSetting(db, 'look', 4); await writeSetting(db, 'size', 3); return db; };
  const state = (db: any) => ({ read: readProgress(db).size, finished: readFinished(db).length, saved: readSaved(db).length, place: readLastPlace(db), look: readSetting(db, 'look', 6, 0), size: readSetting(db, 'size', 5, 1), position: readPlace(db).position });
  let db = await filled(); const before = state(db); assert.deepEqual([before.look, before.size, before.saved], [4, 3, 1]);
  clearReading(db); assert.deepEqual(state(db), { ...before, read: 0, finished: 0, place: undefined, look: 0 });
  await writeSetting(db, 'look', 5); await writeSetting(db, 'goldSeen', 1); clearReading(db); assert.equal(state(db).look, 0); assert.equal(readSetting(db, 'goldSeen', 2, 0), 0);
  await writeSetting(db, 'look', 2); clearReading(db); assert.equal(state(db).look, 2);
  db = await filled(); clearSaved(db); assert.deepEqual(state(db), { ...before, saved: 0 });
  db = await filled(); clearEverything(db); assert.deepEqual(state(db), { read: 0, finished: 0, saved: 0, place: undefined, look: 0, size: 1, position: 0 });
});
test('every pixel picture also exists without its sky', () => {
  const source = readFileSync('src/feed/pictures.ts', 'utf8'), keys = [...source.matchAll(/^  'pixel-(.+-(?:day|night))':/gm)].map(m => m[1]), clear = new Map([...source.matchAll(/^  '([^']+)': \(\) => require\('\.\.\/\.\.\/(assets[^']+)'\)/gm)].map(m => [m[1], m[2]]));
  assert.ok(keys.length > 500); assert.deepEqual(keys.filter(k => !existsSync(clear.get(k) ?? '-')), []); assert.equal(clear.size, keys.length);
});
