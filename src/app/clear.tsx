import Ionicons from '@expo/vector-icons/Ionicons';
import { router } from 'expo-router';
import { useState } from 'react';
import { Modal, Pressable, ScrollView, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { readFinished, readProgress } from '../db/user';
import { useApp } from '../state';
import { Paper, Rule } from '../ui/gold';
import { IconButton } from '../ui/parts';
import { bold, serif } from '../ui/theme';

type What = 'reading' | 'saved' | 'everything';
const count = (n: number, one: string) => `${n.toLocaleString('en')} ${one}${n === 1 ? '' : 's'}`;

/** Three ways to delete. Every one asks again and says what will be lost. */
export default function Clear() {
  const { user, saved, dark, clear, colors: { accent, card, ink, line, paper, soft, tint } } = useApp(), inset = useSafeAreaInsets(), [asked, setAsked] = useState<What>(), [done, setDone] = useState<string>();
  const red = dark ? '#FF9A8B' : '#A3261B', chapters = count(readProgress(user).size, 'read chapter'), verses = count(saved.length, 'saved verse'), finished = readFinished(user).length;
  const seals = finished ? `, your ${finished === 1 ? 'seal' : 'seals'} for finishing the Bible${finished >= 3 ? ' and the golden looks' : ''}` : '';
  const choices: { what: What; icon: 'book-outline' | 'heart-outline' | 'trash-outline'; title: string; text: string; warning: string; after: string }[] = [
    { what: 'reading', icon: 'book-outline', title: 'Clear Bible data', text: 'What you have read, and the places to continue from. Saved verses and settings stay.', warning: `You will lose your progress: ${chapters}${seals}, and the places to continue from.\n\nYour ${verses} and your settings stay.`, after: 'Your Bible data was deleted.' },
    { what: 'saved', icon: 'heart-outline', title: 'Clear favorite verses data', text: 'All verses on the Saved page. What you have read and settings stay.', warning: `You will lose all your favorite verses: ${verses}.\n\nYour reading progress and your settings stay.`, after: 'Your favorite verses were deleted.' },
    { what: 'everything', icon: 'trash-outline', title: 'Clear all data', text: 'Everything above and all settings. The app is like newly installed.', warning: `You will lose everything: ${chapters}${seals}, ${verses}, the places to continue from and all settings.\n\nThe app will be like newly installed.`, after: '' },
  ];
  const now = choices.find(c => c.what === asked);
  return (
    <Paper style={{ paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6 }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/settings'))} />
        <Text accessibilityRole="header" style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>Clear data</Text>
        <View style={{ width: 48 }} />
      </View>
      <Rule />
      <ScrollView contentContainerStyle={{ padding: 20, paddingBottom: inset.bottom + 32, gap: 14, width: '100%', maxWidth: 680, alignSelf: 'center' }}>
        {choices.map(c => (
          <Pressable key={c.what} onPress={() => { setDone(undefined); setAsked(c.what); }} accessibilityRole="button" accessibilityLabel={c.title} accessibilityHint={c.text} style={({ pressed }) => ({ flexDirection: 'row', alignItems: 'center', gap: 16, padding: 18, borderRadius: 14, borderWidth: 1, borderColor: c.what === 'everything' ? red : line, backgroundColor: pressed ? tint : card })}>
            <Ionicons name={c.icon} size={24} color={c.what === 'everything' ? red : accent} />
            <View style={{ flex: 1, gap: 4 }}>
              <Text style={{ fontFamily: bold, fontSize: 17, color: c.what === 'everything' ? red : ink }}>{c.title}</Text>
              <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft }}>{c.text}</Text>
            </View>
          </Pressable>
        ))}
        <Text accessibilityLiveRegion="polite" style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: done ? ink : soft, textAlign: 'center', paddingTop: 6 }}>{done ?? 'Nothing is deleted before you confirm it. The text of the Bible always stays.'}</Text>
      </ScrollView>
      <Modal visible={!!now} transparent animationType="fade" statusBarTranslucent navigationBarTranslucent onRequestClose={() => setAsked(undefined)}>
        <View style={{ flex: 1, backgroundColor: 'rgba(0,0,0,0.6)', justifyContent: 'center', padding: 24 }}>
          {now && <View accessibilityViewIsModal style={{ backgroundColor: paper, borderRadius: 20, borderWidth: 2, borderColor: red, padding: 22, gap: 14, width: '100%', maxWidth: 460, alignSelf: 'center' }}>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 12 }}><Ionicons name="warning" size={28} color={red} /><Text accessibilityRole="header" style={{ flex: 1, fontFamily: bold, fontSize: 20, color: ink }}>{now.title}?</Text></View>
            <Text style={{ fontFamily: serif, fontSize: 16, lineHeight: 24, color: ink }}>{now.warning}</Text>
            <Text style={{ fontFamily: bold, fontSize: 16, color: red }}>This cannot be undone.</Text>
            <Pressable onPress={() => setAsked(undefined)} accessibilityRole="button" style={{ minHeight: 50, borderRadius: 25, backgroundColor: tint, alignItems: 'center', justifyContent: 'center', marginTop: 4 }}><Text style={{ fontFamily: bold, fontSize: 16, color: accent }}>Cancel, keep my data</Text></Pressable>
            <Pressable onPress={() => { setAsked(undefined); setDone(now.after); clear(now.what); }} accessibilityRole="button" style={{ minHeight: 48, alignItems: 'center', justifyContent: 'center' }}><Text style={{ fontFamily: bold, fontSize: 15, color: red }}>Yes, delete</Text></Pressable>
          </View>}
        </View>
      </Modal>
    </Paper>
  );
}
