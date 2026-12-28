import { FlexWidget, OverlapWidget, TextWidget } from 'react-native-android-widget';
import { bold, serif, type Colors } from '../ui/theme';
import { ON_CLEAR, SHADOW } from './VerseWidget';
import type { progressOf } from './words';

type Hex = `#${string}`;
type Props = { progress: ReturnType<typeof progressOf>; place?: { name: string; uri: string }; width: number; height: number; colors: Colors; clear?: boolean };

/** How far the person is in the Bible, a friendly word and the way back to their place. */
export function ProgressWidget({ progress: { rounds, done, total, share, percent, line, book }, place, width, height, colors, clear }: Props) {
  const hex = (c: keyof Colors) => colors[c] as Hex, word = (c: keyof Colors) => ({ color: clear ? ON_CLEAR as Hex : hex(c), ...(clear && SHADOW) }), inner = width - 36, bar = done ? Math.max(12, Math.round(inner * share)) : 0;
  const large = height >= 190 && width >= 260, small = large ? 15 : 13, gap = large ? 14 : 9;
  const roomy = height >= 150, button = height >= 135, title = rounds === 1 ? 'Second reading' : rounds === 2 ? 'Third reading' : 'Your reading';
  return (
    <FlexWidget clickAction="OPEN_URI" clickActionData={{ uri: place?.uri ?? 'versello:///bible' }} accessibilityLabel={`${line} ${done} of ${total} chapters read. ${place ? `Continue at ${place.name}` : 'Open the Bible'}`}
      style={{ width: 'match_parent', height: 'match_parent', ...(!clear && { backgroundColor: hex('paper') }), borderRadius: 24, paddingHorizontal: 18, justifyContent: 'center' }}>
      {roomy && <FlexWidget style={{ width: 'match_parent', flexDirection: 'row', justifyContent: 'space-between', marginBottom: large ? 8 : 4 }}>
        <TextWidget text={title} allowFontScaling={false} maxLines={1} style={{ fontFamily: bold, fontSize: small, ...word('soft') }} />
        {book && width >= 260 ? <TextWidget text={`${book.name}: ${book.done} of ${book.of}`} allowFontScaling={false} maxLines={1} style={{ fontFamily: serif, fontSize: small, ...word('soft') }} /> : null}
      </FlexWidget>}
      <TextWidget text={line} allowFontScaling={false} maxLines={2} truncate="END" style={{ width: inner, fontFamily: bold, fontSize: large ? 22 : width >= 260 ? 18 : 16, lineHeight: large ? 30 : width >= 260 ? 24 : 21, ...word('ink') }} />
      <OverlapWidget style={{ width: inner, height: 12, marginTop: gap, backgroundColor: hex('tint'), borderRadius: 6 }}>
        {bar ? <FlexWidget style={{ width: Math.min(bar, inner), height: 12, backgroundColor: rounds ? hex('gold') : hex('accent'), borderRadius: 6 }} /> : null}
      </OverlapWidget>
      <FlexWidget style={{ width: 'match_parent', flexDirection: 'row', justifyContent: 'space-between', marginTop: 5 }}>
        <TextWidget text={`${done.toLocaleString('en')} of ${total.toLocaleString('en')} chapters`} allowFontScaling={false} maxLines={1} style={{ fontFamily: serif, fontSize: small, ...word('soft') }} />
        {width >= 220 ? <TextWidget text={percent} allowFontScaling={false} maxLines={1} style={{ fontFamily: bold, fontSize: small, ...word('accent') }} /> : null}
      </FlexWidget>
      {button && <FlexWidget style={{ marginTop: gap, backgroundColor: hex('tint'), borderRadius: 20, height: large ? 40 : 34, paddingHorizontal: 15, justifyContent: 'center' }}>
        <TextWidget text={place ? `${width >= 260 ? 'Continue at ' : ''}${place.name}` : 'Open the Bible'} allowFontScaling={false} maxLines={1} truncate="END" style={{ fontFamily: bold, fontSize: small + 1, color: hex('accent') }} />
      </FlexWidget>}
    </FlexWidget>
  );
}
