import type { Mood } from './scenes.ts';

/** What people can choose behind the verses. Saved by number, so new ones go to the end. */
export const BACKS = ['story', 'pixel', 'hills'] as const;
export type Back = (typeof BACKS)[number];

/** The pictures and the words that call them. */
export const STORIES = {
  ark: /\b(ark|noah|flood\w*|rainbow|covenants?|promise[sd]?|doves?|refuge|shelter\w*|faithful\w*|safe\w*|trust\w*|hop(e|es|ed|ing)|house|righteous)\b/i,
  bush: /\b(fire|burn\w*|flames?|holy|holiness|moses|consum\w+|sanctif\w+|anger|worship\w*|spirit|name|voice|behold)\b/i,
  sea: /\b(seas?|deliver\w*|redeem\w*|redemption|mighty|paths?|egypt|rescue\w*|salvation|wonders|slaves?|slavery|freedom|walk\w*|ways?|great|hand)\b/i,
  tent: /\b(stars?|heavens?|nights?|tents?|moon|abraham|offspring|dwell\w*|strangers?|creat(ed|or|ion)|faith|forever|wait\w*)\b/i,
  flock: /\b(sheep|shepherds?|lambs?|flocks?|pastures?|leads?|guides?|gather\w*|astray|lost|people|follow\w*|seeks?|together|brothers|neighbor)\b/i,
  whale: /\b(deep|depths?|pray\w*|cr(y|ied|ies)|distress|calls?|called|swallow\w*|fish|pit|heard|hear|answer\w*|listen\w*|soul)\b/i,
  boat: /\b(winds?|storms?|waves?|afraid|fear|boats?|peace|troubles?|troubled|anxious|anxiety|courage\w*|strength\w*|rock)\b/i,
  star: /\b(born|child|children|shin(e|es|ing)|lights?|gifts?|joy\w*|rejoic\w+|glad\w*|king|kingdom|glory|bethlehem|praise\w*|bless\w*)\b/i,
  wheat: /\b(harvest|sow\w*|reap\w*|fruits?|bread|grain|seeds?|fields?|work\w*|labor\w*|vines?|vineyard|hung(er|ry)|generous\w*|food|earth|grass|poor|deeds|giv(e|es|en|er))\b/i,
  tomb: /\b(rise|risen|rose|raised|resurrection|life|live[sd]?|living|alive|death|dead|eternal|graves?|tomb|new)\b/i,
  cross: /\b(cross|crucified|blood|sins?|sinners?|forgiv\w+|died|dies?|loves?|loved|mercy|mercies|grace|saved?|savior|jesus|christ|evil|devotion)\b/i,
  lamp: /\b(lamps?|words?|laws?|command(s|ments?)?|scriptures?|teach\w*|wis(e|dom)|truth|instruct\w*|understand\w*|written|precepts|knowledge|know|eyes|justice)\b/i,
} satisfies Record<string, RegExp>;
export type Story = keyof typeof STORIES;
export const NAMES = Object.keys(STORIES) as Story[], BY_DAY: readonly Story[] = ['ark', 'flock', 'wheat', 'tomb'];
export const storiesFor = (text: string) => NAMES.filter(n => STORIES[n].test(text));

/** Places are planned in blocks, so going back shows the same pictures again. Pictures keep a distance of `APART` places. */
const BLOCK = 24, APART = 3;
const dice = (n: number) => { let x = Math.imul(n ^ 0x9e3779b9, 0x85ebca6b); x = Math.imul(x ^ (x >>> 13), 0xc2b2ae35); return (x ^ (x >>> 16)) >>> 0; };
/** For every place a picture that suits its verse. */
export function createChooser(textAt: (place: number) => string) {
  const known = new Map<number, Story>();
  const pick = (place: number, taken: (Story | undefined)[]) => {
    const free = NAMES.filter(n => !taken.includes(n)), suits = storiesFor(textAt(place)).filter(n => free.includes(n)), from = suits.length ? suits : free;
    const story = from[dice(place) % from.length];
    known.set(place, story);
    return story;
  };
  /** The first pictures of a block look only at each other. */
  const head = (block: number) => { const out: Story[] = []; for (let i = 0; i < APART; i++) out.push(known.get(block * BLOCK + i) ?? pick(block * BLOCK + i, out)); return out; };
  return (place: number) => {
    const have = known.get(place);
    if (have) return have;
    const block = Math.floor(place / BLOCK), out = head(block), next = head(block + 1);
    for (let i = APART; i < BLOCK; i++) out.push(pick(block * BLOCK + i, [...out.slice(-APART), ...next.slice(0, Math.max(0, i + APART - BLOCK + 1))]));
    return known.get(place)!;
  };
}
/** Chapters that tell one of the stories, as book * 1000 + chapter, from and to. Scrolling through them in order, their picture stays. */
const TOLD: [Story, number, number][] = [
  ['ark', 1006, 1009], ['tent', 1012, 1013], ['tent', 1015, 1015], ['tent', 1018, 1018], ['bush', 2003, 2003], ['sea', 2014, 2015], ['wheat', 8002, 8002], ['flock', 19023, 19023], ['flock', 26034, 26034], ['whale', 32001, 32002],
  ['star', 40001, 40002], ['cross', 40027, 40027], ['tomb', 40028, 40028], ['cross', 41015, 41015], ['tomb', 41016, 41016], ['star', 42002, 42002], ['cross', 42023, 42023], ['tomb', 42024, 42024], ['flock', 43010, 43010], ['cross', 43019, 43019], ['tomb', 43020, 43020],
];
export function storyOfChapter(verse: number) {
  const chapter = Math.floor(verse / 1000);
  return TOLD.find(([, from, to]) => from <= chapter && chapter <= to)?.[0];
}
export function pictureOf(back: 'story' | 'pixel', story: Story, mood: Mood) {
  const look = mood === 'black' ? 'black' : mood === 'all' && BY_DAY.includes(story) ? 'day' : 'night';
  return { key: `${back}-${story}-${look}`, bright: look === 'day' };
}
/** The figures reach up to 73 of 120 parts of the width. On short, wide screens the picture sinks, so the text never covers them. */
export const sink = (width: number, height: number) => Math.max(0, Math.round((width * 73) / 120 - height * (1 - 0.685)));
