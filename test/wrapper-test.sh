#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/bin" "$work/.wkhtmltopdf/bin" "$work/.wkhtmltopdf/etc/fonts" \
  "$work/.wkhtmltopdf/root/usr/local/bin" "$work/cache"

cp "$repo/lib/wkhtmltoimage-app" "$work/bin/wkhtmltoimage"
cp "$repo/lib/wkhtmltoimage" "$work/.wkhtmltopdf/bin/wkhtmltoimage"
chmod +x "$work/bin/wkhtmltoimage" "$work/.wkhtmltopdf/bin/wkhtmltoimage"
cat > "$work/.wkhtmltopdf/root/usr/local/bin/wkhtmltoimage" <<'EOF'
#!/usr/bin/env bash
printf 'LD_LIBRARY_PATH=%s\n' "${LD_LIBRARY_PATH:-}"
printf 'FONTCONFIG_FILE=%s\n' "${FONTCONFIG_FILE:-}"
printf 'XDG_CACHE_HOME=%s\n' "${XDG_CACHE_HOME:-}"
printf 'argc=%s\n' "$#"
for arg in "$@"; do printf 'arg=<%s>\n' "$arg"; done
exit "${FAKE_EXIT:-0}"
EOF
chmod +x "$work/.wkhtmltopdf/root/usr/local/bin/wkhtmltoimage"

set +e
export LD_LIBRARY_PATH=parent-only
output=$(
  XDG_CACHE_HOME="$work/cache" \
  "$work/bin/wkhtmltoimage" 'two words' '*' '$HOME' $'line1\nline2'
)
status=$?
set -e
[[ $status == 0 ]]
[[ $LD_LIBRARY_PATH == parent-only ]]
unset LD_LIBRARY_PATH
grep -q "^LD_LIBRARY_PATH=$work/.wkhtmltopdf/root/usr/lib/x86_64-linux-gnu:$work/.wkhtmltopdf/root/lib/x86_64-linux-gnu:$work/.wkhtmltopdf/root/usr/local/lib:parent-only$" <<< "$output"
grep -q "^FONTCONFIG_FILE=$work/.wkhtmltopdf/etc/fonts/fonts.conf$" <<< "$output"
grep -q "^XDG_CACHE_HOME=$work/cache$" <<< "$output"
grep -q '^argc=4$' <<< "$output"
grep -q '^arg=<two words>$' <<< "$output"
grep -q '^arg=<\*>$' <<< "$output"
grep -q '^arg=<\$HOME>$' <<< "$output"
grep -q '^arg=<line1$' <<< "$output"
grep -q '^line2>$' <<< "$output"

set +e
FAKE_EXIT=7 "$work/bin/wkhtmltoimage" propagated >/dev/null
status=$?
set -e
[[ $status == 7 ]]
echo 'Wrapper environment, argument and exit-code tests passed'
