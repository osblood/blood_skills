#!/usr/bin/env bash
# The skill `blood` is a copy of the one that comes with the compiler, so that it fits our version.
# Never change it here.   scripts/update_blood.sh
set -euo pipefail
from=${BLOOD_HOME:-$HOME/.local/blood}/share/skill
to=$(cd "$(dirname "$0")/.." && pwd)/skills/blood
version=$(tr -d '\n' < "$from/.version")
rm -rf "$to/references" "$to/examples"
cp -r "$from/references" "$from/examples" "$to/"
{
    awk 'NR==1 && /^---$/ {head=1; next} head && /^---$/ {head=0; next} !head' "$from/SKILL.md" | sed '/./,$!d'
    printf '\n## This copy\n\nIt came with Blood %s. All signatures are in `~/.local/blood/share/skill/std.sig` and `pkg.sig`. What we learned on top of it: /skill:blood_use. For a Hero service: /skill:blood_service.\n' "$version"
} > "$to/blood.md"
echo "blood is that of Blood $version"
