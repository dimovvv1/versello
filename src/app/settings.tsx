import Constants from 'expo-constants';
import { router } from 'expo-router';
import { useState, type ReactNode } from 'react';
import { Linking, Pressable, ScrollView, Switch, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readText } from '../db/bible';
import { Backdrop, inkOf } from '../feed/Backdrop';
import { BACKS } from '../feed/choose';
import { useApp } from '../state';
import { IconButton } from '../ui/parts';
import { bold, LOOKS, serif, SIZES } from '../ui/theme';
import { DOWNLOAD } from '../update';

const SAMPLE = 19_023_001, SIZE_NAMES = ['Small', 'Normal', 'Large', 'Larger', 'Largest'], LOOK_NAMES = { system: 'Like phone', light: 'Light', dark: 'Dark', black: 'Black' }, BACK_NAMES = { story: 'Bible stories', pixel: 'Pixel art', hills: 'Landscapes' };

export default function Settings() {
  const { bible, look, setLook, dark, back, setBack, size, scale, setSize, colors: { accent, card, ink, line, paper, soft, tint } } = useApp(), inset = useSafeAreaInsets(), mood = look === 'black' ? 'black' : dark ? 'dark' : 'all';
  return (
    <View style={{ flex: 1, backgroundColor: paper, paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6, borderBottomWidth: 1, borderBottomColor: line }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/'))} />
        <Text accessibilityRole="header" style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>Settings</Text>
        <View style={{ width: 48 }} />
      </View>
      <ScrollView contentContainerStyle={{ padding: 20, paddingBottom: inset.bottom + 32, gap: 32, width: '100%', maxWidth: 680, alignSelf: 'center' }}>
        <Part title="Text size">
          <View style={{ backgroundColor: card, borderWidth: 1, borderColor: line, borderRadius: 14 }}>
            <View style={{ flexDirection: 'row', alignItems: 'center', padding: 6, borderBottomWidth: 1, borderBottomColor: line }}>
              <IconButton icon="remove" label="Smaller text" disabled={size === 0} onPress={() => setSize(size - 1)} />
              <Text accessibilityLiveRegion="polite" style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 16, color: ink }}>{SIZE_NAMES[size]}</Text>
              <IconButton icon="add" label="Larger text" disabled={size === SIZES.length - 1} onPress={() => setSize(size + 1)} />
            </View>
            <Text style={{ padding: 16, fontFamily: serif, fontSize: 19 * scale, lineHeight: 30 * scale, color: ink }}>{readText(bible, SAMPLE, SAMPLE)}</Text>
          </View>
          <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>On the swipe page long verses stay smaller, so they fit on the screen.</Text>
        </Part>
        <Part title="Background">
          <View accessibilityRole="radiogroup" style={{ flexDirection: 'row', justifyContent: 'space-between' }}>
            {BACKS.map(b => {
              const shown = { back: b, story: 'flock', place: 1, mood } as const;
              return (
                <Pressable key={b} onPress={() => setBack(b)} accessibilityRole="radio" accessibilityLabel={BACK_NAMES[b]} accessibilityState={{ checked: back === b }} style={{ alignItems: 'center', gap: 8 }}>
                  <View style={{ borderRadius: 16, borderWidth: 3, borderColor: back === b ? accent : line, overflow: 'hidden' }}>
                    <Backdrop {...shown} width={94} height={168}>
                      <Text allowFontScaling={false} style={{ position: 'absolute', top: 36, left: 10, right: 10, fontFamily: serif, fontSize: 11, lineHeight: 15, color: inkOf(shown).ink }}>The LORD is my shepherd</Text>
                    </Backdrop>
                  </View>
                  <Text style={{ fontFamily: back === b ? bold : serif, fontSize: 14, color: back === b ? accent : ink }}>{BACK_NAMES[b]}</Text>
                </Pressable>
              );
            })}
          </View>
          <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>Behind the verses on the swipe page. Bible stories and pixel art choose a picture that suits the words of the verse.</Text>
        </Part>
        <Part title="Look">
          <View accessibilityRole="radiogroup" style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
            {LOOKS.map(l => (
              <Pressable key={l} onPress={() => setLook(l)} accessibilityRole="radio" accessibilityState={{ checked: look === l }} style={{ flexGrow: 1, flexBasis: '45%', minHeight: 52, paddingHorizontal: 4, borderRadius: 14, borderWidth: look === l ? 2 : 1, borderColor: look === l ? accent : line, backgroundColor: look === l ? tint : card, alignItems: 'center', justifyContent: 'center' }}>
                <Text style={{ fontFamily: look === l ? bold : serif, fontSize: 15, color: look === l ? accent : ink, textAlign: 'center' }}>{LOOK_NAMES[l]}</Text>
              </Pressable>
            ))}
          </View>
          <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>Black is for AMOLED screens. Black pixels are switched off there, which saves battery.</Text>
        </Part>
        <Updates />
        <Part title="About">
          <Text style={{ fontFamily: serif, fontSize: 15, lineHeight: 23, color: soft }}>Versello {Constants.expoConfig?.version}. Free, without ads, accounts or tracking. Everything but the search for updates works without internet.{'\n\n'}Bible text: Berean Standard Bible, public domain.</Text>
          <Pressable onPress={() => router.push('/licences')} accessibilityRole="button" style={{ minHeight: 48, justifyContent: 'center', alignSelf: 'flex-start' }}>
            <Text style={{ fontFamily: bold, fontSize: 15, color: accent }}>Licences</Text>
          </Pressable>
        </Part>
      </ScrollView>
    </View>
  );
}
function Updates() {
  const { update, updates, setUpdates, checkUpdate, colors: { accent, card, chosen, ink, line, soft, tint } } = useApp();
  const [asked, setAsked] = useState<'asking' | 'answered' | 'failed'>();
  const ask = async () => { setAsked('asking'); setAsked((await checkUpdate()) ? 'answered' : 'failed'); };
  const news = update ? `Version ${update.name} is available.` : asked === 'answered' ? 'You have the newest version.' : asked === 'failed' ? 'GitHub did not answer. Are you online?' : '';
  return (
    <Part title="Updates">
      <View style={{ backgroundColor: card, borderWidth: 1, borderColor: line, borderRadius: 14, paddingHorizontal: 16 }}>
        <View style={{ flexDirection: 'row', alignItems: 'center', minHeight: 56, borderBottomWidth: 1, borderBottomColor: line }}>
          <Text style={{ flex: 1, fontFamily: serif, fontSize: 16, color: ink }}>Look for new versions</Text>
          <Switch value={updates} onValueChange={setUpdates} accessibilityLabel="Look for new versions" trackColor={{ true: chosen, false: line }} thumbColor={updates ? accent : soft} />
        </View>
        <View style={{ flexDirection: 'row', alignItems: 'center', minHeight: 56, gap: 12 }}>
          <Text accessibilityLiveRegion="polite" style={{ flex: 1, fontFamily: serif, fontSize: 15, color: update ? ink : soft }}>{asked === 'asking' ? 'Asking GitHub …' : news}</Text>
          <Pressable onPress={update ? () => Linking.openURL(DOWNLOAD).catch(() => {}) : ask} disabled={asked === 'asking'} accessibilityRole="button" style={({ pressed }) => ({ minHeight: 40, justifyContent: 'center', paddingHorizontal: 15, borderRadius: 20, backgroundColor: pressed ? chosen : tint })}>
            <Text style={{ fontFamily: bold, fontSize: 15, color: accent }}>{update ? 'Download' : 'Check now'}</Text>
          </Pressable>
        </View>
      </View>
      <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>Once a day the app asks GitHub for the number of the newest version. Like every website, GitHub sees your internet address. The app sends nothing else about you.</Text>
    </Part>
  );
}
function Part({ title, children }: { title: string; children: ReactNode }) {
  const { colors: { ink } } = useApp();
  return <View style={{ gap: 12 }}><Text accessibilityRole="header" style={{ fontFamily: bold, fontSize: 18, color: ink }}>{title}</Text>{children}</View>;
}
