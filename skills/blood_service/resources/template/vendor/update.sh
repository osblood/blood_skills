#!/usr/bin/env bash
# rpcbin, store and command_line are copies: Blood takes a package from inside the workspace or from Git, and
# Git has no login for our Forge on every machine. Never change them here, but in blood_oschema.
#   vendor/update.sh          takes what is committed in ../blood_oschema
#   vendor/update.sh check    fails when that is something else than the copy
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
from=${BLOOD_OSCHEMA:-$HOME/hero/code/blood_oschema}
rev=$(git -C "$from" rev-parse HEAD)
for lib in rpcbin store command_line; do
    at=lib/$lib
    if [ "${1:-}" = check ]; then
        for f in $(git -C "$from" ls-tree -r --name-only "HEAD:$at"); do
            git -C "$from" show "HEAD:$at/$f" | cmp - "$here/$lib/$f" || { echo "$lib/$f differs from blood_oschema $rev" >&2; exit 1; }
        done
    else
        rm -rf "${here:?}/$lib"
        mkdir -p "$here/$lib"
        git -C "$from" archive "HEAD:$at" | tar -x -C "$here/$lib"
    fi
done
echo "rpcbin, store and command_line: blood_oschema $rev"
