#!/usr/bin/env bash
# One non-blocking, read-only receipt. No watch, trigger, cancel or wait.
set -eu
umask 077
mc=$1
out=$2
head=$3
[[ $head =~ ^[0-9a-f]{40}$ ]] || exit 2
test -f "$mc/tools/ci.py"
mkdir -p "$out/$head"
dir=$(mktemp -d "$out/$head/query.XXXXXX")
nohup bash -c '
  dir=$1
  python3 "$2/tools/ci.py" "$3" > "$dir/raw"
  rc=$?
  mv "$dir/raw" "$dir/receipt"
  printf "%s\n" "$rc" > "$dir/result.tmp"
  mv "$dir/result.tmp" "$dir/result"
' _ "$dir" "$mc" "$head" </dev/null >"$dir/worker.log" 2>&1 &
printf '%s\n' "$dir"
