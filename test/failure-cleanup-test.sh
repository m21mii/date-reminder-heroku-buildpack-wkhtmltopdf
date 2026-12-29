#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/app" "$work/cache" "$work/env"
printf 'invalid cached package' > "$work/cache/wkhtmltox_0.12.6.1-3.jammy_amd64.deb"

set +e
(
  cd "$repo"
  STACK=heroku-24 bin/compile "$work/app" "$work/cache" "$work/env"
) >"$work/output.log" 2>&1
status=$?
set -e
[[ $status != 0 ]] || { echo 'ERROR: corrupt cache did not fail compile' >&2; exit 1; }
grep -q 'cached wkhtmltox checksum is incorrect' "$work/output.log"
if compgen -G "$work/app/.wkhtmltopdf-build.*" >/dev/null; then
  echo 'ERROR: failed compile left a temporary build directory' >&2
  exit 1
fi
echo 'Compile failure cleanup test passed'
