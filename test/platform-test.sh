#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/bin" "$work/app"

cat > "$work/bin/uname" <<'EOF'
#!/usr/bin/env bash
case "${1:-}" in
  -s) printf '%s\n' "${FAKE_UNAME_S:-Linux}" ;;
  -m) printf '%s\n' "${FAKE_UNAME_M:-x86_64}" ;;
  *) echo 'unsupported fake uname argument' >&2; exit 2 ;;
esac
EOF
chmod +x "$work/bin/uname"

run_detect() {
  local stack=$1 os=$2 arch=$3 os_id=$4 os_version=$5 os_file=${6:-$work/os-release}
  if [[ -n $os_id ]]; then
    printf 'ID=%s\nVERSION_ID="%s"\n' "$os_id" "$os_version" > "$work/os-release"
  fi
  set +e
  DETECT_OUTPUT=$(
    STACK=$stack \
    PATH="$work/bin:$PATH" \
    FAKE_UNAME_S=$os \
    FAKE_UNAME_M=$arch \
    WKHTMLTOPDF_OS_RELEASE_FILE=$os_file \
    "$repo/bin/detect" "$work/app" 2>&1
  )
  DETECT_STATUS=$?
  set -e
}

expect_success() {
  local label=$1
  shift
  run_detect "$@"
  [[ $DETECT_STATUS == 0 && $DETECT_OUTPUT == wkhtmltopdf ]] || {
    echo "FAIL $label: status=$DETECT_STATUS output=$DETECT_OUTPUT" >&2
    exit 1
  }
  echo "PASS $label"
}

expect_failure() {
  local label=$1
  shift
  run_detect "$@"
  [[ $DETECT_STATUS != 0 ]] || {
    echo "FAIL $label: detection unexpectedly succeeded" >&2
    exit 1
  }
  echo "PASS $label"
}

expect_success 'valid Heroku-24 Ubuntu amd64' heroku-24 Linux x86_64 ubuntu 24.04
expect_failure 'reject Heroku-22' heroku-22 Linux x86_64 ubuntu 24.04
expect_failure 'reject non-Linux OS' heroku-24 Darwin x86_64 ubuntu 24.04
expect_failure 'reject non-amd64 arch' heroku-24 Linux aarch64 ubuntu 24.04
expect_failure 'reject wrong distribution' heroku-24 Linux x86_64 debian 24.04
expect_failure 'reject Ubuntu 22.04' heroku-24 Linux x86_64 ubuntu 22.04
expect_failure 'reject missing os-release' heroku-24 Linux x86_64 '' '' "$work/missing-os-release"

echo 'All platform detection tests passed'
