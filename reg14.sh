#!/usr/bin/env bash
# REG01 only. Keep the original QA workspace and serialize with its R1.3 lock.
reg14_worker() {
    set -euo pipefail
    umask 077
    exec 8>>run.lock
    if ! flock -n 8; then
        echo '等待原 REG01 任务退出，不中断正在运行的测试。'
        flock 8
    fi
    local name=QA_Codex_REG01_R1.4_START.txt
    local rev=8471a688023f95a5d64c13b825296b324413258e
    local digest=6494a80dbd9d1cb130cc0e3f7ffb62f014bfecdce5eba1c1d974c02146f5de7e
    local base=https://raw.githubusercontent.com/pan277942135/Yujian_Visual_QA
    # The exit trap runs after this function returns.
    file=$(mktemp ./REG01-R14.XXXXXXXX)
    trap 'rm -f -- "$file"' EXIT
    if ! curl --proto '=https' --proto-redir '=https' -fsSL --retry 3 --connect-timeout 15 --max-time 120 "$base/$rev/$name" -o "$file"; then
        gh api -H 'Accept: application/vnd.github.raw+json' "repos/pan277942135/Yujian_Visual_QA/contents/$name?ref=$rev" >"$file"
    fi
    printf '%s  %s\n' "$digest" "$file" | sha256sum -c --status || { echo 'R1.4 指令校验失败，未启动。' >&2; return 1; }
    mv -T -- "$file" "$name"
    trap - EXIT
    echo 'R1.4 指令已校验。仅在 REG01 目录接续。'
    if [[ -s run.log || -s .reg14-started ]]; then
        codex exec resume --last --yolo --skip-git-repo-check - <"$name" 8>&- 9>&-
    else
        printf '%s\n' R1.4 > .reg14-started
        codex exec --yolo --skip-git-repo-check - <"$name" 8>&- 9>&-
    fi
}
launch_reg14() {
    set -euo pipefail
    umask 077
    local dep dir="$HOME/reg13"
    for dep in bash codex flock nohup curl sha256sum mktemp; do
        command -v "$dep" >/dev/null || { echo "缺少 $dep" >&2; return 1; }
    done
    [[ ! -L $dir ]] || { echo '请核对 REG01 工作目录。' >&2; return 1; }
    mkdir -p "$dir"
    cd "$dir"
    [[ -O . && ! -e .git && ! -L run.lock && ! -L reg14.lock && ! -L run14.log && ! -L .reg14-started ]] || return 1
    exec 9>>reg14.lock
    if ! flock -n 9; then
        echo 'REG01 R1.4 正在运行或排队。用 tail -f ~/reg13/run14.log 查看。'
        return 0
    fi
    nohup bash -c "$(declare -f reg14_worker)"$'\n''reg14_worker' </dev/null >>run14.log 2>&1 &
    echo "已提交后台任务 PID $!。用 tail -f ~/reg13/run14.log 查看。"
}
launch_reg14
