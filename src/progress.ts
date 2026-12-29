/** How far something has been read: brown after the first time, gold after the third. */
export type Level = 0 | 1 | 2;
/** A chapter is gold from the third time on, like a book. */
export const chapterLevel = (times: number): Level => (times >= 3 ? 2 : times >= 1 ? 1 : 0);
/** A book is brown when every chapter was read, and gold when every chapter was read three times. */
export function bookLevel(times: number[]): Level {
  const least = Math.min(...times);
  return least >= 3 ? 2 : least >= 1 ? 1 : 0;
}
/** For screen readers, which cannot see the colours. */
export const timesRead = (times: number) => (times === 0 ? '' : times === 1 ? ', read' : `, read ${times} times`);

/**
 * The chapters that were finished by swiping on from one verse to another, as numbers like 43003.
 * Going back finishes nothing, neither does a long jump. A quick swipe may leave out a place, so a few are allowed.
 */
export function finished(from: number, to: number, total: number, chapterAt: (place: number) => number) {
  const done: number[] = [];
  if (to > from && to - from <= 4) for (let place = from + 1; place <= to; place++) if (place === total - 1 || chapterAt(place + 1) !== chapterAt(place)) done.push(chapterAt(place));
  return done;
}

/**
 * Follows somebody who swipes through the Bible and says which chapters were finished, and whether from the beginning (`whole`).
 * Going back and forth at the end finishes a chapter once. After its first verse was seen again it can be finished again.
 */
export function createReader(start: number, total: number, chapterAt: (place: number) => number) {
  const done = new Set<number>(), begun = new Set<number>();
  const pass = (place: number) => { const chapter = chapterAt(place); if (place === 0 || chapterAt(place - 1) !== chapter) { done.delete(chapter); begun.add(chapter); } };
  pass(start);
  return (from: number, to: number) => {
    if (Math.abs(to - from) > 4) pass(to);
    else for (let place = from; place !== to;) pass(place += Math.sign(to - from));
    const found = finished(from, to, total, chapterAt).filter(chapter => !done.has(chapter)).map(chapter => ({ chapter, whole: begun.has(chapter) }));
    for (const { chapter } of found) done.add(chapter);
    return found;
  };
}
