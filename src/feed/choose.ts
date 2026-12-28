import { BY_DAY, CATALOGUE } from './catalogue.ts';
import type { Mood } from './scenes.ts';

/** What people can choose behind the verses. Saved by number, so new ones go to the end. */
export const BACKS = ['story', 'pixel', 'hills'] as const;
export type Back = (typeof BACKS)[number];

/** The twelve pictures that suit many books, and the words that call them. */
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
/** The books and chapters that tell one of them: book * 1000 + chapter, from and to. */
const TOLD: [string, number, number][] = [
  ['ark', 1006, 1009], ['tent', 1012, 1013], ['tent', 1015, 1016], ['tent', 1018, 1018], ['bush', 2003, 2003], ['sea', 2014, 2015], ['wheat', 8002, 8002], ['flock', 19023, 19023], ['lamp', 19119, 19119], ['flock', 26034, 26034], ['whale', 32001, 32002],
  ['star', 40001, 40002], ['cross', 40027, 40027], ['tomb', 40028, 40028], ['boat', 41004, 41004], ['cross', 41015, 41015], ['tomb', 41016, 41016], ['star', 42002, 42002], ['cross', 42023, 42023], ['tomb', 42024, 42024], ['flock', 43010, 43010], ['cross', 43019, 43019], ['tomb', 43020, 43020],
];
/** The name of a picture. */
export type Story = string;
type Scene = { name: Story; told: [number, number][]; words: () => RegExp };
export const GENERAL = Object.keys(STORIES), NAMES: Story[] = [...GENERAL, ...CATALOGUE.map(c => c[0])];

/** Long beginnings of words may go on ("rejoic" finds "rejoicing"), short words must stand alone ("ant" is not in "anticipate"). */
const toWords = (words: string) => new RegExp(`\\b(?:${words.split('|').map(w => (w.length > 4 ? w : `${w}s?\\b`)).join('|')})`, 'i');
const lazy = (words: string) => { let known: RegExp | undefined; return () => (known ??= toWords(words)); };
/** The pictures of every book. */
const BOOKS: Scene[][] = Array.from({ length: 67 }, () => []);
for (const [name, book, told, words] of CATALOGUE) BOOKS[book].push({ name, told, words: lazy(words) });
for (const [name, from, to] of TOLD) BOOKS[Math.floor(from / 1000)].push({ name, told: [[from % 1000, to % 1000]], words: () => STORIES[name as keyof typeof STORIES] });

const unique = (names: Story[]) => [...new Set(names)];
export const storiesFor = (text: string): Story[] => GENERAL.filter(n => STORIES[n as keyof typeof STORIES].test(text));
export const storiesOfBook = (book: number) => unique(BOOKS[book].map(s => s.name));
/** Pictures that tell the chapter of a verse. */
export function storiesOfChapter(verse: number) {
  const chapter = Math.floor(verse / 1000) % 1000;
  return unique(BOOKS[Math.floor(verse / 1_000_000)].filter(s => s.told.some(([from, to]) => from <= chapter && chapter <= to)).map(s => s.name));
}
/** Books that tell no story from chapter to chapter: Job to Ezekiel, Hosea to Obadiah, Micah to Malachi and the letters. There the words count as much as the chapter. */
const free = (book: number) => (book >= 18 && book <= 26) || (book >= 28 && book <= 31) || (book >= 33 && book <= 39) || (book >= 45 && book <= 65);

type Text = { first: number; text: string };
/** Groups of pictures for a verse, the most fitting first. */
export function groupsFor({ first, text }: Text): Story[][] {
  const book = Math.floor(first / 1_000_000), own = storiesOfBook(book), told = storiesOfChapter(first), called = unique(BOOKS[book].filter(s => s.words().test(text)).map(s => s.name));
  const both = told.filter(n => called.includes(n));
  return free(book) ? [both, called, told, storiesFor(text), own, GENERAL] : [both, told, called, own, storiesFor(text), GENERAL];
}

/** Places are planned in blocks, so going back shows the same pictures again. Pictures keep a distance of `APART` places. */
const BLOCK = 24, APART = 3;
const dice = (n: number) => { let x = Math.imul(n ^ 0x9e3779b9, 0x85ebca6b); x = Math.imul(x ^ (x >>> 13), 0xc2b2ae35); return (x ^ (x >>> 16)) >>> 0; };
/** For every place a picture that suits its verse. With `inOrder`, a chapter keeps the pictures that tell it, several take turns every four verses. */
export function createChooser(verseAt: (place: number) => Text | undefined, inOrder = false) {
  const known = new Map<number, Story>();
  const pick = (place: number, taken: (Story | undefined)[]) => {
    const verse = verseAt(place), told = verse && inOrder && !free(Math.floor(verse.first / 1_000_000)) ? storiesOfChapter(verse.first) : [];
    if (told.length) { const story = told[dice(place >> 2) % told.length]; known.set(place, story); return story; }
    let from: Story[] = [];
    for (const group of verse ? groupsFor(verse) : [GENERAL]) { from = group.filter(n => !taken.includes(n)); if (from.length) break; }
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
/** Block prints share one file for dark and black, only the sky behind them changes. */
export function pictureOf(back: 'story' | 'pixel', story: Story, mood: Mood) {
  const look = mood === 'black' || mood === 'goldblack' ? 'black' : mood === 'all' && BY_DAY.has(story) ? 'day' : 'night';
  return { key: `${back}-${story}-${back === 'story' && look !== 'day' ? 'dark' : look}`, bright: look === 'day' };
}
/** The figures reach up to 73 of 120 parts of the width. On short, wide screens the picture sinks, so the text never covers them. */
export const sink = (width: number, height: number) => Math.max(0, Math.round((width * 73) / 120 - height * (1 - 0.685)));
