import { FlatList, Pressable, Text, View } from 'react-native';
import { readText } from '../../db/bible';
import { savedKey } from '../../db/user';
import { useApp } from '../../state';
import { openVerse } from '../../ui/open';
import { Hint, IconButton, Page } from '../../ui/parts';
import { bold, serif } from '../../ui/theme';

export default function Saved() {
  const { bible, saved, save, share, nameOf, scale, colors: { accent, card, ink, line, soft } } = useApp();
  return (
    <Page title="Saved">
      <FlatList
        data={saved}
        keyExtractor={savedKey}
        contentContainerStyle={{ paddingHorizontal: 20, paddingBottom: 32, gap: 12 }}
        ListEmptyComponent={<Hint icon="heart-outline" title="Nothing saved yet" text="Tap the heart on a verse, or tap a verse twice. It stays here, on this phone." />}
        renderItem={({ item }) => (
          <Pressable onPress={() => openVerse(item)} accessibilityRole="button" style={{ backgroundColor: card, borderWidth: 1, borderColor: line, borderRadius: 14, paddingLeft: 16, paddingTop: 16 }}>
            <Text style={{ fontFamily: serif, fontSize: 17 * scale, lineHeight: 26 * scale, color: ink, paddingRight: 16 }}>{readText(bible, item.first, item.last)}</Text>
            <View style={{ flexDirection: 'row', alignItems: 'center' }}>
              <Text style={{ flex: 1, fontFamily: bold, fontSize: 14, color: accent }}>{nameOf(item)}</Text>
              <IconButton icon="share-social-outline" label={`Share ${nameOf(item)}`} color={soft} onPress={() => share(item)} />
              <IconButton icon="heart" label={`Remove ${nameOf(item)} from saved verses`} onPress={() => save(item, 'remove')} />
            </View>
          </Pressable>
        )}
      />
    </Page>
  );
}
