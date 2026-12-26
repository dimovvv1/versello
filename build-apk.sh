#!/usr/bin/env bash
# Builds an app file for Android phones: build/BibleScroll-<version>.apk
# Without arguments for all phones, with "small" only for 64-bit ones (practically all since 2017).
# "emulator" makes one for the virtual phone on this computer.
# It is signed with a test key. A public release needs its own key (see PROGRESS.md).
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
cp android/app/build/outputs/apk/release/app-release.apk "build/BibleScroll-$version$name.apk"
ls -l build
