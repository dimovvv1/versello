import Constants from 'expo-constants';
import Ionicons from '@expo/vector-icons/Ionicons';
import { router, useLocalSearchParams } from 'expo-router';
import { useRef, useState, type ReactNode } from 'react';
import { Linking, Pressable, ScrollView, Switch, Text, View, type ScrollViewInstance } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readFinished } from '../db/user';
import { readText } from '../db/bible';
import { Backdrop, inkOf } from '../feed/Backdrop';
import { BACKS } from '../feed/choose';
import { useApp } from '../state';
import { Leaf, Paper, Rule } from '../ui/gold';
import { IconButton } from '../ui/parts';
import { bold, GOLD, isGold, LOOKS, serif, SIZES } from '../ui/theme';
import { DOWNLOAD } from '../update';

const SAMPLE = 19_023_001, SIZE_NAMES = ['Small', 'Normal', 'Large', 'Larger', 'Largest'], LOOK_NAMES = { system: 'Like phone', light: 'Light', dark: 'Dark', black: 'Black', gold: 'Gold', goldblack: 'Gold on black' }, BACK_NAMES = { story: 'Bible stories', pixel: 'Pixel art', hills: 'Landscapes' };

export default function Settings() {
  const { bible, user, look, setLook, dark, mood, back, setBack, size, scale, setSize, clearWidgets, setClearWidgets, goldSeen, colors: { accent, card, chosen, ink, line, soft, tint } } = useApp(), inset = useSafeAreaInsets(), unlocked = readFinished(user).length >= 3;
  // The hint on the Bible page leads straight to the looks.
  const { part } = useLocalSearchParams<{ part?: string }>(), page = useRef<ScrollViewInstance>(null), led = useRef(part !== 'look');
  return (
    <Paper style={{ paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6 }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/'))} />
        <Text accessibilityRole="header" style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>Settings</Text>
        <View style={{ width: 48 }} />
      </View>
      <Rule />
      <ScrollView ref={page} contentContainerStyle={{ padding: 20, paddingBottom: inset.bottom + 32, gap: 32, width: '100%', maxWidth: 680, alignSelf: 'center' }}>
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
        <Part title="Look" onPlace={y => { if (!led.current) { led.current = true; page.current?.scrollTo({ y: Math.max(0, y - 20), animated: false }); } }}>
          <View accessibilityRole="radiogroup" style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
            {LOOKS.filter(l => !isGold(l) || unlocked).map(l => (
              <Pressable key={l} onPress={() => setLook(l)} accessibilityRole="radio" accessibilityLabel={`${LOOK_NAMES[l]}${isGold(l) && !goldSeen ? ', new' : ''}`} accessibilityState={{ checked: look === l }} style={{ flexDirection: 'row', gap: 7, flexGrow: 1, flexBasis: '45%', minHeight: 52, paddingHorizontal: 4, borderRadius: 14, borderWidth: look === l ? 2 : 1, borderColor: isGold(l) ? GOLD.gold : look === l ? accent : line, backgroundColor: l === 'goldblack' ? '#000000' : look === l ? tint : card, alignItems: 'center', justifyContent: 'center', overflow: 'hidden' }}>
                {l === 'gold' && <Leaf />}
                {isGold(l) && (look === l || !goldSeen) && <Ionicons name={look === l ? 'checkmark-circle' : 'sparkles'} size={17} color={l === 'gold' ? GOLD.goldInk : GOLD.accent} />}
                <Text style={{ fontFamily: look === l || isGold(l) ? bold : serif, fontSize: 15, color: l === 'gold' ? GOLD.goldInk : l === 'goldblack' ? GOLD.accent : look === l ? accent : ink, textAlign: 'center' }}>{LOOK_NAMES[l]}</Text>
              </Pressable>
            ))}
          </View>
          <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>Black is for AMOLED screens. Black pixels are switched off there, which saves battery.</Text>
          {unlocked && <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>The two golden looks are your reward for reading the whole Bible three times: gold and silver ink, on purple parchment like the most precious old Bibles, or on black. Chapters you read once are silver there, and gold when you read them again.</Text>}
        </Part>
        <Part title="Widgets">
          <View style={{ flexDirection: 'row', alignItems: 'center', minHeight: 56, backgroundColor: card, borderWidth: 1, borderColor: line, borderRadius: 14, paddingHorizontal: 16 }}>
            <Text style={{ flex: 1, fontFamily: serif, fontSize: 16, color: ink }}>Clear background</Text>
            <Switch value={clearWidgets} onValueChange={setClearWidgets} accessibilityLabel="Clear background of the widgets" trackColor={{ true: chosen, false: line }} thumbColor={clearWidgets ? accent : soft} />
          </View>
          <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>Your wallpaper shows behind the words and the picture. To add a widget, hold an empty spot on your home screen and look for Versello.</Text>
        </Part>
        <Updates />
        <Part title="About">
          <Text style={{ fontFamily: serif, fontSize: 15, lineHeight: 23, color: soft }}>Versello {Constants.expoConfig?.version}. Free, without ads, accounts or tracking. Everything but the search for updates works without internet.{'\n\n'}Bible text: Berean Standard Bible, public domain.</Text>
          <Pressable onPress={() => router.push('/licences')} accessibilityRole="button" style={{ minHeight: 48, justifyContent: 'center', alignSelf: 'flex-start' }}>
            <Text style={{ fontFamily: bold, fontSize: 15, color: accent }}>Licences</Text>
          </Pressable>
        </Part>
        <Pressable onPress={() => router.push('/clear')} accessibilityRole="button" style={({ pressed }) => ({ minHeight: 52, borderRadius: 14, borderWidth: 1, borderColor: dark ? '#FF9A8B' : '#A3261B', backgroundColor: pressed ? tint : card, alignItems: 'center', justifyContent: 'center' })}>
          <Text style={{ fontFamily: bold, fontSize: 16, color: dark ? '#FF9A8B' : '#A3261B' }}>Clear data</Text>
        </Pressable>
      </ScrollView>
    </Paper>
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
function Part({ title, onPlace, children }: { title: string; onPlace?: (y: number) => void; children: ReactNode }) {
  const { colors: { ink } } = useApp();
  return <View onLayout={onPlace && (e => onPlace(e.nativeEvent.layout.y))} style={{ gap: 12 }}><Text accessibilityRole="header" style={{ fontFamily: bold, fontSize: 18, color: ink }}>{title}</Text>{children}</View>;
}
