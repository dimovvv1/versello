import { Lora_500Medium } from '@expo-google-fonts/lora/500Medium';
import { Lora_600SemiBold } from '@expo-google-fonts/lora/600SemiBold';
import { useFonts } from 'expo-font';
import { Stack } from 'expo-router';
import { SQLiteProvider } from 'expo-sqlite';
import { StatusBar } from 'expo-status-bar';
import * as SystemUI from 'expo-system-ui';
import { useEffect } from 'react';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { BIBLE_ASSET, BIBLE_NAME } from '../db/bibleFile';
import { StateProvider, useApp } from '../state';

export default function Layout() {
  const [ready, error] = useFonts({ Lora_500Medium, Lora_600SemiBold });
  if (!ready && !error) return null;
  return (
    <SafeAreaProvider>
      <SQLiteProvider databaseName={BIBLE_NAME} assetSource={{ assetId: BIBLE_ASSET }}>
        <StateProvider>
          <Screens />
        </StateProvider>
      </SQLiteProvider>
    </SafeAreaProvider>
  );
}

function Screens() {
  const { dark, colors: { paper } } = useApp();
  // Behind all screens, visible for a moment while one slides in.
  useEffect(() => { SystemUI.setBackgroundColorAsync(paper).catch(() => {}); }, [paper]);
  return <><StatusBar style={dark ? 'light' : 'dark'} /><Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: paper } }} /></>;
}
