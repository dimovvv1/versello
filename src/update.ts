import type { SQLiteDatabase } from 'expo-sqlite';
import { readUpdate, writeUpdate } from './db/user.ts';

/** The app is not in a store, so it asks GitHub itself. Nothing about the person is sent. */
const LATEST = 'https://api.github.com/repos/dimovvv1/versello/releases/latest';
export const DOWNLOAD = 'https://github.com/dimovvv1/versello/releases/latest';
const DAY = 24 * 60 * 60 * 1000;

/** "v2.1.0" as 2001000, so versions can be compared and stored as numbers. */
export function versionNumber(name: unknown) {
  const parts = typeof name === 'string' ? /^v?(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/.exec(name) : null;
  return parts ? Number(parts[1]) * 1_000_000 + Number(parts[2]) * 1000 + Number(parts[3]) : undefined;
}
export const versionName = (n: number) => `${Math.floor(n / 1_000_000)}.${Math.floor(n / 1000) % 1000}.${n % 1000}`;

/** The time of the last answer decides, so without internet it is tried again later. A clock that was set back counts as due. */
export const isDue = (checked: number | undefined, now: number) => checked === undefined || Math.abs(now - checked) >= DAY;

/** Asks for the newest version and remembers it. False if there was no usable answer. */
export async function askForUpdate(user: SQLiteDatabase, now = Date.now(), get: typeof fetch = fetch) {
  const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 8000);
  try {
    const answer = await get(LATEST, { signal: stop.signal, headers: { Accept: 'application/vnd.github+json' } });
    const newest = answer.ok ? versionNumber((await answer.json())?.tag_name) : undefined;
    if (newest === undefined) return false;
    await writeUpdate(user, { newest, checked: now });
    return true;
  } catch { return false; } finally { clearTimeout(timer); }
}
/** The newer version, if one is known. */
export function newerThan(current: unknown, user: SQLiteDatabase) {
  const own = versionNumber(current), { newest, hidden } = readUpdate(user);
  return own !== undefined && newest !== undefined && newest > own ? { number: newest, name: versionName(newest), hidden: hidden === newest } : undefined;
}
