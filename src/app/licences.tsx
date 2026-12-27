import { router } from 'expo-router';
import { FlatList, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { LICENCES } from '../licences';
import { useApp } from '../state';
import { IconButton } from '../ui/parts';
import { bold, serif } from '../ui/theme';

const LINES = LICENCES.flatMap(({ title, text }) => [{ title: true, text: title }, ...text.map(t => ({ title: false, text: t }))]);

export default function Licences() {
  const { colors: { ink, line, paper, soft } } = useApp(), inset = useSafeAreaInsets();
  return (
    <View style={{ flex: 1, backgroundColor: paper, paddingTop: inset.top }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', paddingHorizontal: 6, borderBottomWidth: 1, borderBottomColor: line }}>
        <IconButton icon="arrow-back" label="Back" color={ink} onPress={() => (router.canGoBack() ? router.back() : router.replace('/settings'))} />
        <Text accessibilityRole="header" style={{ flex: 1, textAlign: 'center', fontFamily: bold, fontSize: 19, color: ink }}>Licences</Text>
        <View style={{ width: 48 }} />
      </View>
      <FlatList data={LINES} keyExtractor={(_, i) => String(i)} contentContainerStyle={{ padding: 20, paddingBottom: inset.bottom + 32, width: '100%', maxWidth: 680, alignSelf: 'center' }}
        renderItem={({ item, index }) => item.title
          ? <Text accessibilityRole="header" style={{ fontFamily: bold, fontSize: 18, color: ink, marginTop: index ? 28 : 0, marginBottom: 10 }}>{item.text}</Text>
          : <Text style={{ fontFamily: serif, fontSize: 14, lineHeight: 21, color: soft, marginBottom: 8 }}>{item.text}</Text>} />
    </View>
  );
}
