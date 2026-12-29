import { Text } from 'react-native';
import { ICONS } from './icons';

export type IconName = keyof typeof ICONS;
/** An icon of assets/icons.ttf. For a new one write its Ionicons name and run tools/icons.mts. */
export const Icon = ({ name, size, color }: { name: IconName; size: number; color: any }) => <Text allowFontScaling={false} selectable={false} style={{ fontFamily: 'icons', fontSize: size, color }}>{String.fromCodePoint(ICONS[name])}</Text>;
