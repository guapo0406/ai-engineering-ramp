#!/usr/bin/env bash
set -euo pipefail

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required. Install it in WSL and run this script again." >&2
    exit 1
fi

if ! command -v pipx >/dev/null 2>&1; then
    if ! command -v apt-get >/dev/null 2>&1; then
        echo "pipx is missing and this script can only install it with apt-get." >&2
        exit 1
    fi

    sudo apt-get update
    sudo apt-get install -y pipx
fi

pipx ensurepath
export PATH="$HOME/.local/bin:$PATH"

pipx install --force check50
pipx install --force submit50

echo "check50 and submit50 are ready."
echo "If this terminal cannot find them, open a new WSL terminal or run: source ~/.bashrc"
