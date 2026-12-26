/** The spring that brings a page to rest: no bounce, about 0.4 seconds. It ends when less than a pixel is left. */
const PACE = 16;
export const SPRING = { mass: 1, stiffness: PACE * PACE, damping: 2 * PACE, overshootClamping: true, energyThreshold: 1e-7 };

/**
 * Android reports speed 0 when the finger rested for 40 ms before it let go, also after a quick swipe.
 * Then the average of the whole swipe counts, if it was short. `way` in points, `time` in milliseconds.
 */
export function speedOf(reported: number, way: number, time: number) {
  'worklet';
  return Math.abs(reported) < 50 && time > 0 && time < 400 ? (way / time) * 1000 : reported;
}

/**
 * Decides where a released page goes. Runs on the UI thread, so a busy app cannot delay it.
 * `from` is the page the finger started on, `offset` where the list is now, `speed` in points per second (up is positive).
 */
export function release(from: number, offset: number, speed: number, height: number, pages: number) {
  'worklet';
  const moved = offset / height - from;
  // A flick decides by its direction, a slow drag by how far it went.
  const step = Math.abs(speed) > 250 ? Math.sign(speed) : Math.abs(moved) > 0.25 ? Math.sign(moved) : 0;
  const page = Math.min(Math.max(from + step, 0), pages - 1), way = page * height - offset;
  // The page keeps the speed of the finger. Faster than this the spring would shoot past the page and stop hard.
  const limit = Math.abs(way) * PACE * 0.9, velocity = speed * way > 0 ? Math.sign(way) * Math.min(Math.abs(speed), limit) : 0;
  return { page, velocity };
}

/** How many places the list knows about at once, before and after the current one. */
export const BEHIND = 1000, AHEAD = 2000;
/** `end` is the first place after the window. */
export const windowAt = (place: number, total: number) => ({ first: Math.max(0, place - BEHIND), end: Math.min(total, place + AHEAD) });
