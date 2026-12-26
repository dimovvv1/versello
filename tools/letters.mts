/** Writes the width of every letter the Bible text uses, so the app can lay out a verse before drawing it.  node tools/letters.mts */
import { writeFileSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';
import { font } from './font.mts';
const text = (new DatabaseSync('assets/bible/bsb.db', { readOnly: true }).prepare('SELECT text FROM verses WHERE text IS NOT NULL').all() as { text: string }[]);
const letters = [...new Set(text.flatMap(r => [...r.text]))].sort(), lora = font('node_modules/@expo-google-fonts/lora/500Medium/Lora_500Medium.ttf');
writeFileSync('src/feed/letters.ts', `// Written by tools/letters.mts: width of each letter in Lora Medium, in thousandths of the font size. Do not edit.\nexport const LETTERS: Record<string, number> = ${JSON.stringify(Object.fromEntries(letters.map(c => [c, Math.round(lora.width(c) * 1000)])))};\n`);
console.log(letters.length, 'letters');
