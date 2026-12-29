#!/usr/bin/env bash
# Shared platform checks for classic buildpack detect/compile and tests.

wkhtmltopdf_fail() {
  echo "wkhtmltopdf: ERROR: $*" >&2
  exit 1
}

wkhtmltopdf_read_os_release() {
  local file=${1:-/etc/os-release}
  [[ -r $file ]] || wkhtmltopdf_fail "cannot read $file"

  local key value
  WKHTMLTOPDF_OS_ID=''
  WKHTMLTOPDF_OS_VERSION_ID=''
  while IFS='=' read -r key value; do
    value=${value%$'\r'}
    value=${value#\"}
    value=${value%\"}
    case $key in
      ID) WKHTMLTOPDF_OS_ID=$value ;;
      VERSION_ID) WKHTMLTOPDF_OS_VERSION_ID=$value ;;
    esac
  done < "$file"
}

wkhtmltopdf_validate_platform() {
  local stack=${1:-}
  local os=${2:-}
  local arch=${3:-}
  local os_id=${4:-}
  local os_version=${5:-}

  [[ $stack == heroku-24 ]] || wkhtmltopdf_fail 'only STACK=heroku-24 is supported'
  [[ $os == Linux ]] || wkhtmltopdf_fail 'only Linux is supported'
  [[ $arch == x86_64 ]] || wkhtmltopdf_fail 'only amd64 (x86_64) is supported'
  [[ $os_id == ubuntu && $os_version == 24.04 ]] || wkhtmltopdf_fail 'Ubuntu 24.04 is required'
}

wkhtmltopdf_validate_current_platform() {
  local os_file=${WKHTMLTOPDF_OS_RELEASE_FILE:-/etc/os-release}
  wkhtmltopdf_read_os_release "$os_file"
  wkhtmltopdf_validate_platform \
    "${STACK:-}" \
    "$(uname -s)" \
    "$(uname -m)" \
    "$WKHTMLTOPDF_OS_ID" \
    "$WKHTMLTOPDF_OS_VERSION_ID"
}
