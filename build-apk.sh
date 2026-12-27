#!/usr/bin/env bash
# Builds an app file for Android phones: build/Eloquia-<version>.apk
# Without arguments for all phones, with "small" only for 64-bit ones (practically all since 2017).
# "emulator" makes one for the virtual phone on this computer.
# Signed with the key in ~/Eloquia-key (or the folder in ELOQUIA_KEY). Without a key the file gets the public test key
# and "-testkey" in its name.
set -euo pipefail
abi=arm64-v8a,armeabi-v7a; name=""
if [[ ${1:-} == small ]]; then abi=arm64-v8a; name=-arm64; elif [[ ${1:-} == emulator ]]; then abi=x86_64; name=-x86_64; fi
cd "$(dirname "$0")"
. ./env.sh
npx expo prebuild --platform android --no-install
cd android
nice ./gradlew :app:assembleRelease --no-daemon --max-workers=6 --console=plain -PreactNativeArchitectures=$abi
cd ..
version=$(node -p "require('./app.json').expo.version")
mkdir -p build
from=android/app/build/outputs/apk/release/app-release.apk
key="${ELOQUIA_KEY:-$HOME/Eloquia-key}"
if [[ -f $key/eloquia.p12 ]]; then
  signer=$(ls -d "$ANDROID_HOME"/build-tools/*/apksigner | sort -V | tail -1)
  "$signer" sign --ks "$key/eloquia.p12" --ks-key-alias eloquia --ks-pass "file:$key/password.txt" --out "build/Eloquia-$version$name.apk" "$from"
  rm -f "build/Eloquia-$version$name.apk.idsig"
else
  echo "No key in $key, using the public test key."
  cp "$from" "build/Eloquia-$version$name-testkey.apk"
fi
ls -l build
