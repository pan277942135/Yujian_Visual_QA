#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
test "$(git rev-parse HEAD)" = f177361236e1d5aef5ee0c42e2dcb2b6483ba168
test ! -e app/src/androidTest/java/com/yujian/ai/ui/recorddetail/DetailWindowProbeTest.kt
cp "$here/DetailWindowProbeTest.kt" app/src/androidTest/java/com/yujian/ai/ui/recorddetail/
if [[ ! -s debug.keystore ]]; then
  keytool -genkeypair -noprompt -keystore debug.keystore -storepass android -alias androiddebugkey -keypass android -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
fi
export SOURCE_SHA=$(git rev-parse HEAD)
gradle -Pandroid.aapt2FromMavenOverride="$ANDROID_HOME/build-tools/35.0.0/aapt2" :app:assembleDebug :app:assembleDebugAndroidTest --max-workers=2 --console=plain --no-daemon
