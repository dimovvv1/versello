/** The spring that brings a page to rest: no bounce, about 0.4 seconds. It ends when less than a pixel is left. */
const PACE = 16;
export const SPRING = { mass: 1, stiffness: PACE * PACE, damping: 2 * PACE, overshootClamping: true, energyThreshold: 1e-7 };

/**
 * Decides where a released page goes. Runs on the UI thread, so a busy app cannot delay it.
 * `from` is the page the finger started on, `offset` where the list is now, `speed` in points per second (up is positive).
 */
export function release(from: number, offset: number, speed: number, height: number, pages: number) {
  'worklet';
  const moved = offset / height - from;
  // A flick decides by its direction, a slow drag by how far it went.
  const step = Math.abs(speed) > 250 ? Math.sign(speed) : Math.abs(moved) > 0.4 ? Math.sign(moved) : 0;
  const page = Math.min(Math.max(from + step, 0), pages - 1), way = page * height - offset;
  // The page keeps the speed of the finger. Faster than this the spring would shoot past the page and stop hard.
  const limit = Math.abs(way) * PACE * 0.9, velocity = speed * way > 0 ? Math.sign(way) * Math.min(Math.abs(speed), limit) : 0;
  return { page, velocity };
}
