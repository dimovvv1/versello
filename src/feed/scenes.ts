/** Drawn landscapes at different times of the day. Text colours are tested for contrast in tests/app.test.mts. */
export type Scene = { sky: [string, string, string]; sun: string; hills: [string, string, string]; ink: string; soft: string };

const light = { ink: '#FFF9EE', soft: '#FFF1DA' }, dark = { ink: '#22281F', soft: '#33392C' };
/** Text colours, also for the pictures. tools/art/make.py checks them there. */
export const INKS = { light, dark };
export const SCENES: Scene[] = [
  { sky: ['#14213D', '#27406B', '#3D5C86'], sun: '#F3E3B8', hills: ['#22385C', '#182A48', '#0E1A30'], ...light }, // moonlight
  { sky: ['#F6E7CE', '#F3D3A6', '#EDB987'], sun: '#FFF6DF', hills: ['#C98F62', '#A06A46', '#6F4630'], ...dark }, // wheat at noon
  { sky: ['#123B3A', '#1C5552', '#2A6B62'], sun: '#F0C674', hills: ['#1A4B45', '#123833', '#0A2523'], ...light }, // deep forest
  { sky: ['#4A1F2D', '#7A3035', '#9C4532'], sun: '#FFD08A', hills: ['#6A2A30', '#4A1C26', '#2C1119'], ...light }, // red dusk
  { sky: ['#DCE9E4', '#C3DBD6', '#A9CBC8'], sun: '#FFFBEF', hills: ['#86AFA9', '#5E8D88', '#3C6664'], ...dark }, // morning mist
  { sky: ['#1B2A2F', '#2F4A4E', '#4A6766'], sun: '#E8D9B5', hills: ['#33504F', '#233A3B', '#142526'], ...light }, // before the rain
  { sky: ['#F4DCD3', '#EDC3B4', '#E2A596'], sun: '#FFF3E4', hills: ['#BF7F74', '#935A57', '#633B3E'], ...dark }, // first light
  { sky: ['#0F2F4F', '#17507A', '#266A92'], sun: '#FFE3A6', hills: ['#14466A', '#0E3350', '#081F33'], ...light }, // by the sea
  { sky: ['#E9E6C9', '#D5D8A9', '#BBC48C'], sun: '#FFFCEB', hills: ['#94A267', '#6E7F49', '#48572F'], ...dark }, // olive grove
  { sky: ['#3B2A20', '#5E412C', '#7D5735'], sun: '#FFCB7D', hills: ['#523825', '#38261A', '#20150F'], ...light }, // desert night
];
const NIGHT = SCENES.filter(s => s.ink === light.ink);
/** The dark ones with a black sky and a dim moon. */
export const BLACKOUT: Scene[] = NIGHT.map(s => ({ ...s, sky: ['#000000', '#000000', '#000000'], sun: s.sky[2], hills: [s.hills[1], s.hills[2], '#000000'] }));
export type Mood = 'all' | 'dark' | 'black';
/** Never two alike before all were shown. */
export function sceneAt(place: number, mood: Mood = 'all') {
  if (mood === 'all') return SCENES[(place * 7) % SCENES.length];
  return (mood === 'dark' ? NIGHT : BLACKOUT)[(place * 5) % NIGHT.length];
}
