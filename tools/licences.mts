// Writes src/licences.ts: the licence texts of everything inside the app. Run it after a build when packages changed,
// it reads from the build which packages really ended up in the app.
import { existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

const MAP = 'android/app/build/generated/sourcemaps/react/release/index.android.bundle.map';
const read = (f: string) => readFileSync(f, 'utf8').replace(/\r/g, '');
const paragraphs = (t: string) => t.trim().split(/\n\s*\n/).map(p => p.split('\n').map(l => l.trim()).filter(l => !/^-+$/.test(l)).join(' ').trim()).filter(p => /[a-z]/i.test(p));

const roots = new Set<string>();
for (const file of JSON.parse(read(MAP)).sources as string[]) {
  const at = file.lastIndexOf('node_modules/');
  if (at < 0) continue;
  const parts = file.slice(at + 13).split('/');
  roots.add(file.slice(file.indexOf('node_modules/'), at + 13) + parts.slice(0, parts[0].startsWith('@') ? 2 : 1).join('/'));
}
const groups: Record<string, string[]> = { MIT: [], ISC: [] };
for (const root of [...roots].sort()) {
  const { name, license, author } = JSON.parse(read(`${root}/package.json`)), kind = license.split(' ')[0];
  if (!groups[kind]) throw new Error(`${name} has the licence ${license}, add its text here`);
  const file = readdirSync(root).find(f => /^licen[sc]e(\.md|\.txt)?$/i.test(f));
  const holders = file ? read(`${root}/${file}`).split('\n').map(l => l.trim()).filter(l => /^copyright .*(\d{4}|\(c\)|©)/i.test(l)) : [];
  groups[kind].push(`${name}: ${holders.join(', ') || (name.startsWith('@react-native/') ? 'Copyright (c) Meta Platforms, Inc. and affiliates.' : name.startsWith('expo') ? 'Copyright (c) 650 Industries, Inc. (aka Expo)' : `Copyright (c) ${String(author?.name ?? author ?? name).replace(/ *<.*/, '')}`)}`);
}
const permission = (file: string, from: RegExp) => { const p = paragraphs(read(file)), at = p.findIndex(x => from.test(x)); if (at < 0) throw new Error(file); return p.slice(at); };
const apache = paragraphs(read('node_modules/typescript/LICENSE.txt'));
const bsd = ['Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:', '1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.', '2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.', '3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.', 'THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.'];
const parts = [
  { title: 'Versello', text: [...paragraphs(read('LICENSE')).slice(1, 2), 'Versello is under the MIT License. Its text is below.'] },
  { title: 'Bible text', text: ['The Holy Bible, Berean Standard Bible, BSB, is in the public domain.'] },
  { title: 'Font Lora: SIL Open Font License', text: paragraphs(read('node_modules/@expo-google-fonts/lora/LICENSE_FONT')) },
  { title: 'MIT License', text: [...groups.MIT, 'expo-font: Copyright (c) 2015-present 650 Industries, Inc. (aka Expo)', 'Ionicons: Copyright (c) 2015-present Ionic (http://ionic.io/)', 'Hermes, Yoga, Fresco: Copyright (c) Meta Platforms, Inc. and affiliates.', ...permission('LICENSE', /^Permission is/)] },
  { title: 'ISC License', text: [...groups.ISC, ...permission('node_modules/semver/LICENSE', /^Permission/)] },
  { title: 'BSD License', text: ['glog: Copyright (c) 2008, Google Inc.', 'double-conversion: Copyright 2006-2011, the V8 project authors.', 'libwebp: Copyright (c) 2010, Google Inc.', 'Zstandard: Copyright (c) Meta Platforms, Inc. and affiliates.', ...bsd] },
  { title: 'Apache License 2.0', text: ['AndroidX, Material Components, Guava, Gson: The Android Open Source Project and Google', 'Kotlin and its libraries: JetBrains s.r.o. and contributors', 'AndroidSVG: Paul LeBeau, Cave Rock Software Ltd.', 'OkHttp, Okio, zstd-kmp: Square, Inc. and Block, Inc.', 'Folly, fbjni, SoLoader: Meta Platforms, Inc. and affiliates', ...apache] },
];
writeFileSync('src/licences.ts', `/** Written by tools/licences.mts. */\nexport const LICENCES: { title: string; text: string[] }[] = ${JSON.stringify(parts, null, 1)};\n`);
console.log(parts.map(p => `${p.title}: ${p.text.length}`).join('\n'));
