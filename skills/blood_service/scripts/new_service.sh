#!/usr/bin/env bash
# Puts the template service in a repo, under its own name.
#   new_service.sh REPO_FOLDER SERVICE PACKAGE
# SERVICE is the name on the socket (blood_notes), PACKAGE the short Blood name (notes).
# Files that are there already are kept, and named.
set -euo pipefail
[ $# = 3 ] || { sed -n '2,5s/^# //p' "$0"; exit 2; }
repo=$1 name=$2 pkg=$3
[[ $name =~ ^[a-z][a-z0-9_]*$ && $pkg =~ ^[a-z][a-z0-9_]*$ ]] || { echo "names are snake_case" >&2; exit 2; }
from=$HOME/hero/code/blood_skills/skills
mkdir -p "$repo"
cd "$from/blood_service/resources/template"
find . -type f | while read -r f; do
    to=$repo/${f//test_blood_demo/$name}
    [ ! -e "$to" ] || { echo "kept $to"; continue; }
    mkdir -p "$(dirname "$to")"
    sed -e "s/test_blood_demo/$name/g" -e "s/^namespace demo\b/namespace $pkg/" -e "s/\bdemo\./$pkg./g" -e "s/name: \"demo\"/name: \"$pkg\"/" "$f" > "$to"
    chmod --reference="$f" "$to"
done
[ -e "$repo/services/$name/oschema" ] || ln -s oschemas "$repo/services/$name/oschema"
[ -e "$repo/Makefile" ] && echo "kept $repo/Makefile" || cp "$from/blood_makefile/resources/Makefile" "$repo/Makefile"
[ -e "$repo/lib.mk" ] || cp "$HOME/hero/code/blood_lib/scripts/lib.mk" "$repo/lib.mk"
make --no-print-directory -C "$repo" libs BLOOD_LIB="$HOME/hero/code/blood_lib"
[ -e "$repo/package.lock" ] || (cd "$repo" && "$(command -v blood || echo "$HOME/.local/blood/blood")" pkg lock)
echo "made $name in $repo. Now: cd $repo && make build"
