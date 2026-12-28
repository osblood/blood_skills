#!/usr/bin/env bash
# Gives a repo what a testable window needs:
#   add_window.sh FOLDER          ui_debug, rpcbin and command_line in vendor/, and build_window.sh
#   add_window.sh FOLDER NAME     also a small program, package NAME, that works at once
# Your own files are kept. The copies in vendor/ and build_window.sh are written anew.
set -euo pipefail
[ $# -ge 1 ] && [ $# -le 2 ] || { sed -n '2,5p' "$0" >&2; exit 2; }
skill=$(cd "$(dirname "$0")/.." && pwd)
office=${BLOOD_OFFICE:-$HOME/hero/code/blood_office}
name=${2:-}
[[ -z $name || $name =~ ^[a-z][a-z0-9_]*$ ]] || { echo "a name has small letters, digits and _" >&2; exit 2; }
git -C "$office" cat-file -e HEAD:ui_debug/window || { echo "get blood_office first: lab repo pull blood_office" >&2; exit 1; }
mkdir -p "$1/vendor/ui_debug"
to=$(cd "$1" && pwd)
[ "$to" != "$(cd "$office" && pwd)" ] || { echo "blood_office is where this comes from" >&2; exit 2; }
take() { mkdir -p "$to/$2"; git -C "$office" archive "HEAD:$1" | tar -x -C "$to/$2"; }
take vendor/rpcbin vendor/rpcbin
take vendor/command_line vendor/command_line
take ui_debug/api vendor/ui_debug/api
take ui_debug/window vendor/ui_debug/window
sed -i 's|"../../vendor/|"../../|' "$to"/vendor/ui_debug/*/package.blood
git -C "$office" rev-parse HEAD > "$to/vendor/ui_debug.rev"
cp "$skill/resources/build_window.sh" "$to/"
parts='"vendor/rpcbin", "vendor/command_line", "vendor/ui_debug/api", "vendor/ui_debug/window"'
if [ -n "$name" ] && [ ! -e "$to/$name" ]; then
    take ui_debug/example "$name"
    sed -i -e "s/ui_debug_example/$name/" -e "s/NAME: str = \"greeter\"/NAME: str = \"$name\"/" "$to/$name"/*.blood
    sed -i -e 's|"../window"|"../vendor/ui_debug/window"|' -e 's|"../../vendor/command_line"|"../vendor/command_line"|' -e 's|^/// .*|/// `'"$name"'`: a window that agents can test.|' "$to/$name/package.blood"
fi
if [ ! -e "$to/workspace.blood" ]; then
    printf 'Workspace {\n    toolchain: "0.0.25"\n    members: [%s%s]\n}\n' "${name:+\"$name\", }" "$parts" > "$to/workspace.blood"
else
    for m in $name vendor/rpcbin vendor/command_line vendor/ui_debug/api vendor/ui_debug/window; do
        grep -q "\"$m\"" "$to/workspace.blood" || echo "add to the members in $to/workspace.blood: \"$m\""
    done
fi
grep -qs '^/\?target/\?$' "$to/.gitignore" || printf 'target/\n.blood/\n' >> "$to/.gitignore"
if [ -n "$name" ]; then echo "next: cd $to && blood pkg lock && ./build_window.sh $name.main target/$name"
else echo "next: use ui_debug.run in the place of ui.run, with the dependency from the skill, then: blood pkg lock"; fi
