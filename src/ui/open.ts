import { router } from 'expo-router';
import type { Range } from '../db/user';
/** Opens the chapter at a verse and marks it. */
export function openVerse(v: Range) {
  router.push({ pathname: '/read', params: { book: Math.floor(v.first / 1_000_000), chapter: Math.floor(v.first / 1000) % 1000, first: v.first % 1000, last: v.last % 1000 } });
}
/** Swipes through the whole Bible, from a verse or from where it was left. */
export const openScroll = (from?: number) => router.push({ pathname: '/scroll', params: from ? { from } : {} });
/** `at` is the verse to go on with. Other than in `openVerse` it is not marked. */
export const openChapter = (book: number, chapter: number, at?: number) => router.push({ pathname: '/read', params: at ? { book, chapter, at } : { book, chapter } });
