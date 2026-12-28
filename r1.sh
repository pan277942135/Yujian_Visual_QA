#!/usr/bin/env bash
# Run in Bash on the development VM. The existing Main session UUID is supplied locally.
set -euo pipefail
umask 077
resume_main_task() {
    set -euo pipefail
    umask 077
    local sid=$1 root=$2
    local base=https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA/ea73dcee6b025ebc13f808d3dfbfd01d41df8bde/R1
    local index=c7e55fb0c4dbc917e8212cfa188c6b03bb853160e37758a4c4c8222531121bb2
    local media=b10334c3d487cfd8f5071b7d22745801d544da38802211d7583e50a6e72cf72f
    local old="$HOME/yujian/main-long" url=https://github.com/pan277942135/Yujian_App_Aistudio.git
    local origin='' part h work prompt
    local -a reuse=()
    export RUN="$root/run"
    mkdir -p "$root/download" "$RUN"
    cd "$root/download"
    echo 'R1 · 核对下载清单及 11 个素材分卷'
    download_checked() {
        local file=$1 expected=$2
        if [[ -f $file ]] && echo "$expected  $file" | sha256sum -c --status; then return; fi
        curl --proto '=https' --proto-redir '=https' -fsSL --retry 4 --connect-timeout 15 --max-time 240 "$base/$file" -o "$file.part"
        echo "$expected  $file.part" | sha256sum -c --status || { echo "校验失败 $file" >&2; return 1; }
        mv -f -- "$file.part" "$file"
    }
    download_checked DOWNLOAD.sha256 "$index"
    while read -r h part; do
        [[ $part =~ ^R1_(Main_RC2\.zip|Media\.zip\.[0-9]{2})$ ]] || return 1
        download_checked "$part" "$h"
        echo "已校验 $part"
    done < DOWNLOAD.sha256
    sha256sum --quiet -c DOWNLOAD.sha256
    cat R1_Media.zip.?? > "$root/media.zip"
    echo "$media  $root/media.zip" | sha256sum -c --status
    python3 -m zipfile -e R1_Main_RC2.zip "$root/kit"
    python3 -m zipfile -e "$root/media.zip" "$root/kit"
    (cd "$root/kit" && sha256sum --quiet -c SHA256SUMS)
    echo 'R1 · 交接包完整，准备独立 Main 目录'
    if git -C "$old" rev-parse --git-dir >/dev/null 2>&1; then
        origin=$(git -C "$old" remote get-url origin || true)
        case "$origin" in
            https://github.com/pan277942135/Yujian_App_Aistudio|https://github.com/pan277942135/Yujian_App_Aistudio.git|git@github.com:pan277942135/Yujian_App_Aistudio|git@github.com:pan277942135/Yujian_App_Aistudio.git)
                url="$origin"; reuse=(--reference-if-able "$old" --dissociate) ;;
        esac
    fi
    work="$root/main"
    git clone --single-branch --branch main "${reuse[@]}" "$url" "$work"
    cd "$work"
    [[ $(git branch --show-current) == main && $(git rev-parse HEAD) == "$(git rev-parse origin/main)" && -z $(git status --porcelain) ]]
    git log -1 --format='Main %H %s'
    if [[ -r "$HOME/yujian/android-env.sh" ]]; then
        set +u
        source "$HOME/yujian/android-env.sh"
        set -euo pipefail
        cd "$work"
    fi
    export RUN="$root/run"
    prompt="接续原 Main 开发会话，仅执行本次 QA R1→RC2 新任务。原 157 任务继续封存。唯一允许修改的产品根为 $work，先确认当前目录，若不同先切换到该目录，禁止改旧工作树。资源根 $root/kit，仓外 RUN=$RUN。立即完整读取 $root/kit/START.md 和 $root/kit/RC2.md，按其全部合同执行开发、修复、完整模拟器自测。仅在全部条件通过后正常推送 main，跟进准确提交的准入、CI 和 APK 交付。持续记录结果至 $RUN。不得代签独立 QA 或发布。"
    echo "R1 · 证据目录 $RUN"
    exec codex resume --all -C "$work" --add-dir "$RUN" "$sid" "$prompt"
}
launch_r1() {
    local sid=${1:-} name=yj-r1-main root
    [[ $sid =~ ^[a-fA-F0-9]{8}(-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}$ ]] || { echo "请传入原 Main Codex 会话 UUID，未启动。" >&2; return 2; }
    local dep
    for dep in git curl python3 sha256sum codex tmux; do
        command -v "$dep" >/dev/null || { echo "云机缺少 $dep" >&2; return 1; }
    done
    if ! tmux has-session -t "=$name" 2>/dev/null; then
        mkdir -p "$HOME/yujian"
        root=$(mktemp -d "$HOME/yujian/r1-XXXXXXXX")
        {
            echo 'set -euo pipefail'
            declare -f resume_main_task
            printf 'resume_main_task %q %q\n' "$sid" "$root"
        } > "$root/runner.sh"
        echo "R1 · 私有工作目录 $root"
        tmux new-session -d -s "$name" -c "$root" "bash -c 'bash ./runner.sh; rc=\$?; echo \"本次命令已结束，退出码 \$rc。请核对输出。按回车关闭。\"; read -r _'"
    fi
    if [[ -n ${TMUX:-} ]]; then
        tmux switch-client -t "=$name"
    else
        tmux attach-session -t "=$name" </dev/tty
    fi
}
launch_r1 "$@"
