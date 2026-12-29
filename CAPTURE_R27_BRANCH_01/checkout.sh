#!/usr/bin/env bash
# Usage: bash checkout.sh /path/to/existing/Yujian_App_Aistudio [/private/checkout]
# The branch gets its own refs, index and working directory. No Main checkout changes.
set -euo pipefail
umask 077
here=$(cd "$(dirname "$0")" && pwd -P)
src=$(git -C "$1" rev-parse --show-toplevel)
home="$HOME/.local/state/yujian-qa"
dir=$(realpath -m "${2:-$HOME/yujian-fish-r27}")
branch=codex/fish-recognition-flow
task=YUJIAN_FISH_RECOGNITION_FLOW
allow=4a7b017dfa321fa0b3ae64466c917004dfb9a9cf
url=$(git -C "$src" remote get-url origin)
case "$url" in
  https://github.com/pan277942135/Yujian_App_Aistudio|https://github.com/pan277942135/Yujian_App_Aistudio.git|git@github.com:pan277942135/Yujian_App_Aistudio.git|ssh://git@github.com/pan277942135/Yujian_App_Aistudio.git) ;;
  *) echo 'VERIFY_ORIGIN_AND_EXISTING_CREDENTIAL_HELPER' >&2; exit 2 ;;
esac
case "$dir/" in "$src/"*|"/") echo 'USE_A_SEPARATE_PRIVATE_DIRECTORY' >&2; exit 2 ;; esac
mkdir -p "$home"
exec 8>"$home/fish-bootstrap.lock"
flock -n 8 || { echo 'OTHER_FISH_BOOTSTRAP_ACTIVE'; exit 75; }
if [[ ! -e "$dir" ]]; then
  python3 -B "$here/guard.py" checkout --path "$(dirname "$dir")"
  # Reuse immutable Git objects on the same filesystem without sharing index, refs or alternates.
  [[ "$(git -C "$src" rev-parse --is-shallow-repository)" == false ]] || { echo 'A_FULL_LOCAL_SOURCE_IS_REQUIRED_FOR_LOCAL_SEED'; exit 2; }
  [[ ! -s "$(git -C "$src" rev-parse --path-format=absolute --git-path objects/info/alternates)" ]] || { echo 'USE_A_STANDALONE_SEED'; exit 2; }
  mkdir -p "$(dirname "$dir")"
  git clone --local --no-checkout --no-tags --single-branch --branch main "$src" "$dir"
  git -C "$dir" remote set-url origin "$url"
  git -C "$dir" config --add remote.origin.fetch "+refs/heads/$branch:refs/remotes/origin/$branch"
  git -C "$dir" fetch --no-tags origin "refs/heads/main:refs/remotes/origin/main" "refs/heads/$branch:refs/remotes/origin/$branch"
  git -C "$dir" switch --create "$branch" --track "origin/$branch"
fi
cd "$dir"
[[ "$(git rev-parse --show-toplevel)" == "$dir" && "$(git remote get-url origin)" == "$url" ]] || { echo 'EXISTING_DESTINATION_NOT_MATCHED'; exit 2; }
[[ "$(git branch --show-current)" == "$branch" ]] || { echo 'PRESERVE_EXISTING_CHECKOUT'; exit 2; }
[[ -z "$(git status --porcelain=v1 --untracked-files=all)" ]] || { echo 'PRIVATE_CHANGES_EXIST_RESUME_WITHOUT_RESET'; exit 2; }
git fetch --no-tags origin "refs/heads/main:refs/remotes/origin/main" "refs/heads/$branch:refs/remotes/origin/$branch"
if [[ "$(git rev-parse HEAD)" != "$(git rev-parse "origin/$branch")" ]]; then
  if git merge-base --is-ancestor HEAD "origin/$branch"; then
    git merge --ff-only "origin/$branch"
  elif ! git merge-base --is-ancestor "origin/$branch" HEAD; then
    echo 'DIVERGED_HISTORY_REVIEW_BOTH_HEADS'; exit 2
  else
    echo 'LOCAL_AHEAD_RETAINED_REVIEW_BEFORE_PUSH'
  fi
fi
main=$(git rev-parse origin/main)
head=$(git rev-parse HEAD)
git merge-base --is-ancestor "$allow" "$main"
git merge-base --is-ancestor "$allow" "$head"
git show origin/main:harness/task_authorizations/YUJIAN_FISH_RECOGNITION_FLOW.json | python3 -c '
import json,sys
a=json.load(sys.stdin)
if (a["branch"]!="codex/fish-recognition-flow" or a["task_id"]!="YUJIAN_FISH_RECOGNITION_FLOW"
    or "CAPTURE_R27_FIX_01" not in a["stage_policy"]["development_stages"]):
    sys.exit("NEEDS_CURRENT_MAIN_AUTHORIZATION")
'
printf 'branch=%s\nhead=%s\norigin_main=%s\nworktree=%s\n' "$branch" "$head" "$main" "$dir"
[[ -z "${YUJIAN_TASK_ID:-}" || "${YUJIAN_TASK_ID:-}" == "$task" ]] || { echo 'CONFLICTING_TASK_ID'; exit 2; }
[[ -z "${GITHUB_HEAD_REF:-}" && -z "${GITHUB_REF_NAME:-}" ]] || { echo 'USE_A_SEPARATE_INTERACTIVE_SHELL'; exit 2; }
log=$(mktemp "$home/admission.XXXXXXXX.log")
git show "origin/main:scripts/validate_control_plane_admission.py" > "$log.py"
python3 "$log.py" --repo-root "$dir" --task-id "$task" --base-main-sha "$main" --head-sha "$head" | tee "$log"
grep -Fxq 'CONTROL_PLANE_ADMISSION=PASS' "$log"
grep -Fq "mode=AUTHORIZED_TASK_BRANCH branch=$branch task_id=$task" "$log"
[[ "$(git rev-parse HEAD)" == "$head" && "$(git rev-parse origin/main)" == "$main" ]]
printf 'CHECKOUT_READY admission=%s\n' "$log"
