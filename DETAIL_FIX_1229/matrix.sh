#!/usr/bin/env bash
set -euo pipefail
root=$(realpath -m "$1")
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$root"
[[ $ANDROID_SERIAL == emulator-* && $DISPOSABLE_DETAIL_AVD == YES ]]
[[ $(adb shell getprop ro.kernel.qemu | tr -d '\r') == 1 ]]
pkg=com.yujian.ai.uiv2
for p in "$pkg" "$pkg.test"; do
  [[ -z $(adb shell pm path "$p" 2>/dev/null || true) ]] || exit 3
done
rc=0
for profile in std compact large; do
  case "$profile" in
    std) export SIZE=786x1744 DENSITY=320 FONT=1.0 ;;
    compact) export SIZE=694x1536 DENSITY=320 FONT=1.0 ;;
    large) export SIZE=720x1480 DENSITY=320 FONT=1.2 ;;
  esac
  echo "----- $profile / $SIZE / $FONT -----"
  bash "$here/probe.sh" "$root/$profile" || rc=1
  adb uninstall "$pkg.test" || true
  adb uninstall "$pkg" || true
  adb shell rm -f /sdcard/d1229.mp4
done
exit "$rc"
