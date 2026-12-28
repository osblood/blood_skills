#!/bin/sh
# Builds a window program on a Linux machine without the UI libraries in the system:
#   ./build_window.sh PACKAGE.main target/NAME
# It builds a copy in target/window-VERSION, with `ui` from the Blood checkout at the version in
# workspace.blood, and the libraries in $BLOOD_UI_HOME. From the skill blood_ui_debug: change it there.
set -eu
[ $# -eq 2 ] || { sed -n '2,3p' "$0" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
src=${BLOOD_SRC:-$HOME/hero/code/blood}
home=${BLOOD_UI_HOME:-$HOME/.local/blood-ui}
ver=$(sed -n 's/.*toolchain: "\(.*\)".*/\1/p' "$here/workspace.blood")
stage=$here/target/window-$ver
blood=$(command -v blood || echo "$HOME/.local/blood/blood")
[ -x "$home/bin/ui-clang" ] || { echo "$home is not there: see 'What the machine needs' in the skill blood_ui_debug" >&2; exit 1; }
if [ ! -f "$stage/ready" ]; then
    mkdir -p "$stage"
    git -C "$src" archive "v$ver" pkg/ui pkg/abi pkg/color pkg/gpu pkg/motion pkg/zip pkg/xml pkg/verify pkg/image | tar -x -C "$stage"
    touch "$stage/ready"
fi
own=$(tr '\n' ' ' < "$here/workspace.blood" | sed 's/.*members: *\[\([^]]*\)\].*/\1/' | tr -d '"' | tr ',' ' ')
members=
for p in $own; do
    mkdir -p "$stage/$p"
    cp -r "$here/$p/." "$stage/$p/"
    old=$(cd "$stage/$p" && find . -type f | while read -r f; do [ -e "$here/$p/$f" ] || echo "$stage/$p/$f"; done)
    [ -z "$old" ] || { printf 'no longer in the source; delete these copies and build again:\n%s\n' "$old" >&2; exit 1; }
    # `ui` and what it needs come from the copy; other packages of Blood stay as they are.
    sed -i -E '/name: "(ui|ui\.[a-z_]+|abi|color|gpu|motion|zip|xml|verify|image)"/{s/, source: \.Blood//;s/, allow_callbacks: \[[^]]*\]//;}' "$stage/$p/package.blood"
    members="$members\"$p\", "
done
for p in abi color gpu motion zip xml verify image ui ui/authority ui/doc ui/handoff ui/render_plan ui/tokens; do members="$members\"pkg/$p\", "; done
printf 'Workspace { toolchain: "%s", members: [%s] }\n' "$ver" "${members%, }" > "$stage/workspace.blood"
case $2 in /*) out=$2 ;; *) out=$here/$2 ;; esac
cd "$stage" && BLOOD_CC="$home/bin/ui-clang" "$blood" build "$1" -o "$out"
