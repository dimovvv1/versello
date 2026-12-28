/** Paper and ink of the reading screens, taken from the landscapes of the feed. Contrast is tested in tests/app.test.mts. */
export const LIGHT = { paper: '#FBF5EA', card: '#FFFDF8', line: '#E7DCC8', ink: '#22281F', soft: '#66604F', accent: '#8A4B2F', tint: '#F6E3C5', chosen: '#EBCF9F', read: '#F6E3C5', readInk: '#8A4B2F', gold: '#E9B730', goldInk: '#3B2A00', ripple: '#00000018' };
export const DARK: Colors = { paper: '#171411', card: '#221E19', line: '#3A332A', ink: '#EFE6D6', soft: '#ADA28F', accent: '#E8AB86', tint: '#3D2F1F', chosen: '#58422A', read: '#3D2F1F', readInk: '#E8AB86', gold: '#D9A62E', goldInk: '#241A00', ripple: '#FFFFFF22' };
/** For AMOLED screens: black pixels are switched off. */
export const BLACK: Colors = { paper: '#000000', card: '#000000', line: '#2E2923', ink: '#E6DDCD', soft: '#A39885', accent: '#E8AB86', tint: '#2A2017', chosen: '#46341F', read: '#2A2017', readInk: '#E8AB86', gold: '#D9A62E', goldInk: '#241A00', ripple: '#FFFFFF22' };
/** Unlocked by reading the whole Bible three times: gold and silver ink on purple parchment, like the most precious Bibles of the 6th century. */
export const GOLD: Colors = { paper: '#340F27', card: '#260A1C', line: '#80592F', ink: '#F8EBCB', soft: '#CFC4CB', accent: '#F4CC5E', tint: '#4B1A37', chosen: '#642849', read: '#C9C0C8', readInk: '#340F27', gold: '#D9A032', goldInk: '#210616', ripple: '#FFFFFF22' };
/** The same ink on pure black, for AMOLED screens. */
export const GOLDBLACK: Colors = { paper: '#000000', card: '#000000', line: '#5E431A', ink: '#F8EBCB', soft: '#C4BBC2', accent: '#F4CC5E', tint: '#241A08', chosen: '#463310', read: '#C9C0C8', readInk: '#1A1206', gold: '#D9A032', goldInk: '#1A1206', ripple: '#FFFFFF22' };
export type Colors = typeof LIGHT;
export const serif = 'Lora_500Medium', bold = 'Lora_600SemiBold';

/** Saved by number, so new ones go to the end. */
export const LOOKS = ['system', 'light', 'dark', 'black', 'gold', 'goldblack'] as const;
export type Look = (typeof LOOKS)[number];
/** The looks that are unlocked by the third reading. */
export const isGold = (look: string) => look === 'gold' || look === 'goldblack';
/** Text sizes to choose from, on top of the size set on the phone. */
export const SIZES = [0.85, 1, 1.15, 1.3, 1.5], NORMAL = 1;
