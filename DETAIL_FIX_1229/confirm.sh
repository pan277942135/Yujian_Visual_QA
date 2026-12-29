#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if [[ $SET == grid ]]; then
    bash "$here/matrix.sh" "$1"
else
    bash "$here/probe.sh" "$1/std"
fi
