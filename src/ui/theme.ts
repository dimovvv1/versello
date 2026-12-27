/** Paper and ink of the reading screens, taken from the landscapes of the feed. Contrast is tested in tests/app.test.mts. */
export const LIGHT = { paper: '#FBF5EA', card: '#FFFDF8', line: '#E7DCC8', ink: '#22281F', soft: '#66604F', accent: '#8A4B2F', tint: '#F6E3C5', chosen: '#EBCF9F', gold: '#E9B730', goldInk: '#3B2A00', ripple: '#00000018' };
export const DARK: Colors = { paper: '#171411', card: '#221E19', line: '#3A332A', ink: '#EFE6D6', soft: '#ADA28F', accent: '#E8AB86', tint: '#3D2F1F', chosen: '#58422A', gold: '#D9A62E', goldInk: '#241A00', ripple: '#FFFFFF22' };
/** For AMOLED screens: black pixels are switched off. */
export const BLACK: Colors = { paper: '#000000', card: '#000000', line: '#2E2923', ink: '#E6DDCD', soft: '#A39885', accent: '#E8AB86', tint: '#2A2017', chosen: '#46341F', gold: '#D9A62E', goldInk: '#241A00', ripple: '#FFFFFF22' };
export type Colors = typeof LIGHT;
export const serif = 'Lora_500Medium', bold = 'Lora_600SemiBold';

/** Saved by number, so new ones go to the end. */
export const LOOKS = ['system', 'light', 'dark', 'black'] as const;
export type Look = (typeof LOOKS)[number];
/** Text sizes to choose from, on top of the size set on the phone. */
export const SIZES = [0.85, 1, 1.15, 1.3, 1.5], NORMAL = 1;
