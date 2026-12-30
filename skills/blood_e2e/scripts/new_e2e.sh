#!/usr/bin/env bash
# Puts tests in containers into a Blood repo: integration_tests/e2e, with one scenario that runs. new_e2e.sh REPO_FOLDER [FOLDER_IN_IT]
set -euo pipefail
repo=$(realpath "$1") to=$(realpath "$1")/${2:-integration_tests/e2e} name=$(basename "$(realpath "$1")")
[ ! -e "$to/.collection_hflow_tests" ] || { echo "$to is there already"; exit 1; }
mkdir -p "$to"
cp -r "$(dirname "$0")/../examples/e2e/." "$to/"
find "$to" -type f \( -name '*.hflow' -o -name '*.toml' -o -name .collection_hflow_tests \) -exec sed -i "s|MYREPO|$name|g; s|HOME_DIR|$HOME|g" {} +
echo "made $to; run it: cd $repo && lab test --hflow --scenario one_box"
