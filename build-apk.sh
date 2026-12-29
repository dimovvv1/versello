#!/usr/bin/env bash
# Builds an app file for Android phones: build/Versello-<version>.apk
# Without arguments for all phones, with "small" only for 64-bit ones (practically all since 2017).
# "emulator" makes one for the virtual phone on this computer.
# Signed with the key in ~/Eloquia-key (made when the app had that name) or in the folder SIGNING_KEY names. Without the key it stops.
# SIGNING_KEY=test takes the public test key instead and puts "-testkey" in the name.
# TEST=1 adds a page to play the pages for finishing the Bible (tools/test) and puts "-test" in the name.
set -euo pipefail
abi=arm64-v8a,armeabi-v7a; name=""
if [[ ${1:-} == small ]]; then abi=arm64-v8a; name=-arm64; elif [[ ${1:-} == emulator ]]; then abi=x86_64; name=-x86_64; fi
cd "$(dirname "$0")"
key="${SIGNING_KEY:-$HOME/Eloquia-key}"
if [[ $key != test && ! -f $key/eloquia.p12 ]]; then echo "No signing key in $key. Set SIGNING_KEY to its folder, or to test."; exit 1; fi
. ./env.sh
if [[ ${TEST:-} == 1 ]]; then
  name=$name-test
  trap 'cp "$ROOT/.cache/start.ts" "$ROOT/src/start.ts"; rm -f "$ROOT/src/app/test.tsx"' EXIT
  cp src/start.ts .cache/start.ts; cp tools/test/test.tsx src/app/test.tsx; echo "export const START: string | undefined = '/test';" > src/start.ts
fi
npx expo prebuild --platform android --no-install
cd android
# Smaller file: native code is stored compressed, unused resources and the part for moving GIF pictures are left out.
# So are Fresco's parts for blurring and for turning JPEG pictures, the app has neither.
smaller="-Pandroid.packagingOptions.excludes=**/libnative-filters.so,**/libnative-imagetranscoder.so -Pexpo.useLegacyPackaging=true -Pandroid.enableShrinkResourcesInReleaseBuilds=true -Pexpo.gif.enabled=false"
nice ./gradlew :app:assembleRelease --no-daemon --max-workers=6 --console=plain -PreactNativeArchitectures=$abi $smaller
cd ..
version=$(node -p "require('./app.json').expo.version")
mkdir -p build
from=android/app/build/outputs/apk/release/app-release.apk
if [[ $key != test ]]; then
  signer=$(ls -d "$ANDROID_HOME"/build-tools/*/apksigner | sort -V | tail -1)
  "$signer" sign --ks "$key/eloquia.p12" --v1-signing-enabled false --ks-key-alias eloquia --ks-pass "file:$key/password.txt" --out "build/Versello-$version$name.apk" "$from"
  rm -f "build/Versello-$version$name.apk.idsig"
else
  cp "$from" "build/Versello-$version$name-testkey.apk"
fi
ls -l build
