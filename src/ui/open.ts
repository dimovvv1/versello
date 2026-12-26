import { router } from 'expo-router';
import type { Range } from '../db/user';
/** Opens the chapter at a verse and marks it. */
export function openVerse(v: Range) {
  router.push({ pathname: '/read', params: { book: Math.floor(v.first / 1_000_000), chapter: Math.floor(v.first / 1000) % 1000, first: v.first % 1000, last: v.last % 1000 } });
}
export const openChapter = (book: number, chapter: number) => router.push({ pathname: '/read', params: { book, chapter } });
