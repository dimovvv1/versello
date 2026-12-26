/** Small seeded random generator (mulberry32): the same seed always gives the same order. */
function random(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function permutation(size: number, seed: number) {
  const next = random(seed), order = Array.from({ length: size }, (_, i) => i);
  for (let i = size - 1; i > 0; i--) {
    const j = Math.floor(next() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  return order;
}

/**
 * An endless feed without storing it: position 0, 1, 2… → which verse.
 * Every round shows each verse exactly once. What was at the end of one round never opens the next one.
 */
export function createOrder(size: number, seed: number) {
  const rounds = new Map<number, number[]>(), guard = Math.min(50, Math.floor(size / 4));
  const raw = (round: number) => permutation(size, (seed + Math.imul(round, 0x9e3779b1)) >>> 0);
  function build(round: number) {
    const order = raw(round);
    if (round === 0 || guard === 0) return order;
    // Swaps stay out of the last `guard` places, so the end of every round is that of its raw order.
    const recent = new Set(raw(round - 1).slice(size - guard));
    let free = guard;
    for (let i = 0; i < guard; i++) {
      if (!recent.has(order[i])) continue;
      while (free < size - guard && recent.has(order[free])) free++;
      if (free >= size - guard) break;
      [order[i], order[free]] = [order[free], order[i]];
      free++;
    }
    return order;
  }
  return (position: number) => {
    const round = Math.floor(position / size);
    let order = rounds.get(round);
    if (!order) {
      if (rounds.size > 3) rounds.clear();
      rounds.set(round, order = build(round));
    }
    return order[position - round * size];
  };
}
