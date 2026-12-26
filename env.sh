# Usage: . ./env.sh   All tools and caches stay inside this folder.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PATH="$ROOT/.tools/node/bin:$PATH" npm_config_cache="$ROOT/.cache/npm" EXPO_NO_TELEMETRY=1 DO_NOT_TRACK=1
export __UNSAFE_EXPO_HOME_DIRECTORY="$ROOT/.cache/expo"
# Android build tools. JAVA_TOOL_OPTIONS keeps them from writing into the real home folder.
export JAVA_HOME="$ROOT/.tools/jdk" ANDROID_HOME="$ROOT/.tools/android" ANDROID_USER_HOME="$ROOT/.cache/android-user" GRADLE_USER_HOME="$ROOT/.cache/gradle"
export JAVA_TOOL_OPTIONS="-Duser.home=$ROOT/.cache/java-home" PATH="$ROOT/.tools/jdk/bin:$ROOT/.tools/android/cmdline-tools/latest/bin:$ROOT/.tools/android/platform-tools:$PATH"
mkdir -p "$ANDROID_USER_HOME" "$ROOT/.cache/java-home"
