import type { Book } from '../db/query.ts';
import type { Verse } from '../db/bible.ts';
import { fitBetween, LINE } from '../feed/fit.ts';
import { createOrder } from '../feed/shuffle.ts';

/** The figures of a picture reach up to 73 of 120 parts of its width. */
const FIGURES = 73 / 120;
export const PAD = 16, FRAME = 8, REFERENCE = 26, LARGEST = 24;
/** Longer verses are left out rather than written smaller. Only very small widgets go down to 12. */
const smallestIn = (width: number, height: number) => (width < 300 || height < 140 ? 12 : 14);

/** Where words and picture go. A tall widget has the picture below the words, a wide one beside them. */
export function placesIn(width: number, height: number) {
  const tall = height >= width * 0.95;
  const picture = tall ? { width, height: Math.round(width * FIGURES) } : { width: Math.round(Math.min(width * (width < 300 ? 0.36 : 0.47), (height - FRAME * 2) / FIGURES)), height: height - FRAME * 2 };
  const text = tall ? { width: width - PAD * 2, height: height - picture.height - PAD - REFERENCE - 6 } : { width: width - picture.width - FRAME - PAD - 10, height: height - (height < 140 ? 10 : 20) - REFERENCE };
  return { tall, picture, text };
}
/** The verse for a place and its font size. Only verses that fit take turns, each one once before any comes again. */
export function verseFor(verses: Verse[], place: number, seed: number, width: number, height: number, scale = 1) {
  const { text } = placesIn(width, height), smallest = smallestIn(width, height), wish = Math.round(LARGEST * Math.min(Math.max(scale, 0.8), 1.3));
  let fitting = verses.filter(v => fitBetween(v.text, text.width, text.height, smallest, smallest) !== undefined);
  // A tiny widget: the shortest verses, cut off if need be.
  if (fitting.length < 30) fitting = verses.toSorted((a, b) => a.text.length - b.text.length).slice(0, 30);
  const verse = fitting[createOrder(fitting.length, seed)(place)];
  return { verse, size: fitBetween(verse.text, text.width, text.height, wish, smallest) ?? smallest };
}
export const lineOf = (size: number) => Math.round(size * LINE);

/** Said when nothing special happened, a new one every day. */
const DAILY = ['One chapter takes only a few minutes.', 'A little every day adds up.', 'Every chapter counts.', 'Your place is kept for you.', 'Good to have you here.'];

/** How far the person is. A second and a third reading of the whole Bible begin again at zero. */
export function progressOf(books: Book[], read: Map<number, number>, at: number | undefined, day: number) {
  const chapters = books.flatMap(b => Array.from({ length: b.chapters }, (_, i) => b.id * 1000 + i + 1)), times = (c: number) => read.get(c) ?? 0;
  const rounds = Math.min(chapters.reduce((least, c) => Math.min(least, times(c)), 3), 3), full = rounds === 3, count = (list: number[]) => list.filter(c => times(c) > rounds).length;
  const total = chapters.length, done = full ? total : count(chapters), left = total - done;
  const book = at ? books[Math.floor(at / 1_000_000) - 1] : undefined, own = book ? chapters.filter(c => Math.floor(c / 1000) === book.id) : [], inBook = full ? own.length : count(own), leftInBook = own.length - inBook;
  const share = done / total;
  const line = full ? 'Three times through the whole Bible!'
    : done === 0 ? (rounds ? 'You read the whole Bible! Begin again?' : 'One chapter is a good start.')
    : left <= 10 ? `Only ${left === 1 ? 'one chapter' : `${left} chapters`} to go in the whole Bible!`
    : book && leftInBook === 0 ? `You finished ${book.name}. What comes next?`
    : book && own.length > 1 && leftInBook === 1 ? `One more chapter and ${book.name} is finished.`
    : book && inBook > 0 && leftInBook <= 5 ? `Only ${leftInBook} chapters left in ${book.name}.`
    : share >= 0.5 && share < 0.52 ? 'Halfway through the Bible!'
    : DAILY[day % DAILY.length];
  // Never 100% before the end, and never 0% after the first chapter.
  const percent = done === 0 ? '0%' : done < total && share < 0.01 ? 'under 1%' : `${done === total ? 100 : Math.floor(share * 100)}%`;
  return { rounds, done, total, share, percent, line, book: book && { name: book.name, done: inBook, of: own.length } };
}
