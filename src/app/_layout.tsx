import { Lora_500Medium } from '@expo-google-fonts/lora/500Medium';
import { Lora_600SemiBold } from '@expo-google-fonts/lora/600SemiBold';
import { useFonts } from 'expo-font';
import { router, Stack, usePathname } from 'expo-router';
import { Pressable, Text } from 'react-native';
import { SQLiteProvider } from 'expo-sqlite';
import { StatusBar } from 'expo-status-bar';
import * as SystemUI from 'expo-system-ui';
import { useCallback, useEffect, useState } from 'react';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { START } from '../start';
import { BIBLE_ASSET, BIBLE_NAME } from '../db/bibleFile';
import { waitingPage } from '../db/user';
import { StateProvider, useApp } from '../state';

export default function Layout() {
  const [ready, error] = useFonts({ Lora_500Medium, Lora_600SemiBold });
  // After all data was cleared, everything is read again as on the first day.
  const [life, setLife] = useState(0), fresh = useCallback(() => setLife(n => n + 1), []);
  if (!ready && !error) return null;
  return (
    <SafeAreaProvider>
      <SQLiteProvider databaseName={BIBLE_NAME} assetSource={{ assetId: BIBLE_ASSET }}>
        <StateProvider key={life} onFresh={fresh}>
          <Screens />
        </StateProvider>
      </SQLiteProvider>
    </SafeAreaProvider>
  );
}

function Screens() {
  const { user, dark, colors: { paper } } = useApp(), path = usePathname();
  // Behind all screens, visible for a moment while one slides in.
  useEffect(() => { SystemUI.setBackgroundColorAsync(paper).catch(() => {}); }, [paper]);
  // The app was closed before the page for a full reading was seen.
  useEffect(() => { const timer = setTimeout(() => { if (START) router.push(START as never); else if (waitingPage(user)) router.push('/finished'); }, 700); return () => clearTimeout(timer); }, [user]);
  return <><StatusBar style={dark ? 'light' : 'dark'} /><Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: paper } }} />
    {START && path !== START && path !== '/finished' && <Pressable onPress={() => router.push(START as never)} accessibilityRole="button" style={{ position: 'absolute', left: 14, bottom: 130, minHeight: 44, justifyContent: 'center', paddingHorizontal: 16, borderRadius: 22, backgroundColor: '#1F6F5C' }}><Text style={{ fontFamily: 'Lora_600SemiBold', fontSize: 14, color: '#FFFFFF' }}>Test page</Text></Pressable>}
  </>;
}
