import type { Verse } from '../db/bible';
import type { Scene } from '../feed/scenes';
import { FlexWidget, ImageWidget, OverlapWidget, SvgWidget, TextWidget, type ImageWidgetSource } from 'react-native-android-widget';
import { bold, serif } from '../ui/theme';
import { FRAME, lineOf, PAD, placesIn } from './words';

type Hex = `#${string}`;
export type Behind = { sky: string; ink: string; soft: string; file?: string; hills?: Scene; cropped?: boolean; clear?: boolean };
/** On a clear background words are light with a dark shadow, whatever the wallpaper looks like. */
export const ON_CLEAR = '#FFFDF2', SHADOW = { textShadowColor: '#000000', textShadowRadius: 4, textShadowOffset: { width: 0, height: 1 } } as const;
type Props = { verse: Verse; size: number; width: number; height: number; behind: Behind };

/** A verse and the picture that suits it. Not drawn by React Native: only the parts of the widget package work here. */
export function VerseWidget({ verse, size, width, height, behind: { sky, ink, soft, file, hills, cropped, clear } }: Props) {
  const { tall, picture, text } = placesIn(width, height), chapter = Math.floor(verse.first / 1000);
  // Pictures without sky are only as high as their figures.
  const tallness = cropped ? Math.round(picture.width * 657 / 1080) : picture.width * 2;
  const words = (
    <FlexWidget style={{ width: tall ? 'match_parent' : text.width + PAD, height: 'match_parent', paddingLeft: PAD, paddingRight: tall ? PAD : 0, paddingTop: tall ? PAD : 0, justifyContent: tall ? 'flex-start' : 'center' }}>
      <TextWidget text={verse.text} allowFontScaling={false} truncate="END" maxLines={Math.max(1, Math.floor(text.height / lineOf(size)))} style={{ width: text.width, fontFamily: serif, fontSize: size, lineHeight: lineOf(size), color: (clear ? ON_CLEAR : ink) as Hex, ...(clear && SHADOW) }} />
      <TextWidget text={verse.reference} allowFontScaling={false} maxLines={1} style={{ fontFamily: bold, fontSize: 13, color: (clear ? ON_CLEAR : soft) as Hex, marginTop: 6, ...(clear && SHADOW) }} />
    </FlexWidget>
  );
  const art = hills ? <SvgWidget svg={landscape(hills, picture.width, picture.height, clear)} style={{ width: picture.width, height: picture.height }} />
    : file ? <ImageWidget image={file as ImageWidgetSource} imageWidth={picture.width} imageHeight={tallness} resizeMode="stretch" style={{ width: picture.width, height: tallness, marginTop: (tall ? height : picture.height) - tallness }} /> : null;
  return (
    <OverlapWidget clickAction="OPEN_URI" clickActionData={{ uri: `versello:///read?book=${Math.floor(chapter / 1000)}&chapter=${chapter % 1000}&first=${verse.first % 1000}&last=${verse.last % 1000}` }} accessibilityLabel={`${verse.text} ${verse.reference}`}
      style={{ width: 'match_parent', height: 'match_parent', ...(!clear && { backgroundColor: sky as Hex }), borderRadius: 24, overflow: 'hidden' }}>
      {tall ? (hills ? <OverlapWidget style={{ width: picture.width, height: picture.height, marginTop: height - picture.height }}>{art}</OverlapWidget> : art)
        : <OverlapWidget style={{ width: picture.width, height: picture.height, marginLeft: width - picture.width - FRAME, marginTop: FRAME, borderRadius: 18, overflow: 'hidden' }}>{art}</OverlapWidget>}
      {words}
    </OverlapWidget>
  );
}
/** The landscape of the swipe page, drawn for a small space. */
function landscape({ sky, sun, hills }: Scene, w: number, h: number, clear?: boolean) {
  const hill = (color: string, top: number, shift: number) => `<ellipse cx="${w * (0.5 + shift)}" cy="${h * top + w * 0.6}" rx="${w * 1.1}" ry="${w * 0.6}" fill="${color}"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset="1" stop-color="${sky[2]}"/></linearGradient></defs>${clear ? '' : `<rect width="${w}" height="${h}" fill="url(#s)"/>`}<circle cx="${w * 0.33}" cy="${h * 0.45}" r="${Math.min(w, h) * 0.17}" fill="${sun}"/>${hill(hills[0], 0.52, 0.28)}${hill(hills[1], 0.66, -0.42)}${hill(hills[2], 0.82, 0.12)}</svg>`;
}
