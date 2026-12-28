import type { ReactNode } from 'react';
import { Image, StyleSheet, Text, View, type StyleProp, type ViewStyle } from 'react-native';
import { useApp } from '../state';
import { bold } from './theme';

/** Drawn by tools/art/gilding.py. The model are the purple Bibles of the 6th century, written in gold and silver ink. */
export const VELLUM = require('../../assets/gold/vellum.webp');
const LEAF = require('../../assets/gold/leaf.webp'), VINE = require('../../assets/gold/vine.webp'), FLOURISH = require('../../assets/gold/flourish.webp'), CORNER = require('../../assets/gold/corner.webp'), RING = require('../../assets/gold/ring.webp');
/** Fills its parent, also under its padding. */
const Fill = ({ file }: { file: number }) => <View pointerEvents="none" style={StyleSheet.absoluteFill}><Image source={file} fadeDuration={0} accessible={false} resizeMode="cover" style={{ width: '100%', height: '100%' }} /></View>;

/** The ground of a screen: plain paper, or purple parchment in the first golden look. */
export function Paper({ style, children }: { style?: StyleProp<ViewStyle>; children: ReactNode }) {
  const { look, colors: { paper } } = useApp();
  return <View style={[{ flex: 1, backgroundColor: paper }, style]}>{look === 'gold' && <Fill file={VELLUM} />}{children}</View>;
}
/** Beaten gold behind a button. Its parent needs `overflow: 'hidden'`. */
export const Leaf = () => <Fill file={LEAF} />;
/** The line under a headline: in the golden look two twisted twigs with thorns. */
export function Rule() {
  const { gilded, colors: { line } } = useApp();
  return gilded ? <View style={{ height: 22, overflow: 'hidden' }}><Image source={VINE} fadeDuration={0} accessible={false} resizeMode="repeat" style={{ width: '100%', height: 22 }} /></View> : <View style={{ height: 1, backgroundColor: line }} />;
}
export const Flourish = ({ width = 140, style }: { width?: number; style?: StyleProp<ViewStyle> }) => <View style={style}><Image source={FLOURISH} fadeDuration={0} accessible={false} style={{ width, height: (width * 66) / 420 }} /></View>;
/** Thorny twigs in the corners. */
export function Corners({ size, inset = 0, top = inset, lower = true }: { size: number; inset?: number; top?: number; lower?: boolean }) {
  const one = (place: object, x: number, y: number) => <Image source={CORNER} fadeDuration={0} accessible={false} style={{ position: 'absolute', width: size, height: size, ...place, transform: [{ scaleX: x }, { scaleY: y }] }} />;
  return <View pointerEvents="none" style={StyleSheet.absoluteFill}>{one({ left: inset, top }, 1, 1)}{one({ right: inset, top }, -1, 1)}{lower && one({ left: inset, bottom: inset }, 1, -1)}{lower && one({ right: inset, bottom: inset }, -1, -1)}</View>;
}
/** The number of a chapter inside the crown of thorns. */
export function ChapterHead({ chapter }: { chapter: number }) {
  const { gilded, colors: { accent } } = useApp();
  if (!gilded) return null;
  return (
    <View accessible={false} importantForAccessibility="no-hide-descendants" style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 6, paddingBottom: 18 }}>
      <Flourish width={100} />
      <View style={{ width: 96, height: 96, alignItems: 'center', justifyContent: 'center' }}><Fill file={RING} /><Text allowFontScaling={false} style={{ fontFamily: bold, fontSize: 28, color: accent }}>{chapter}</Text></View>
      <Flourish width={100} />
    </View>
  );
}
