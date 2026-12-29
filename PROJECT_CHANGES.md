# Changes from the pinned upstream baseline

- Upstream repository: https://github.com/khanlou/heroku-buildpack-wkhtmltopdf
- Upstream commit: 54b7cfe7fc119db349cc5bebb0774929c7bb2ef0
- Project import commit: 4ece8691c4c4103b03c2b5ac3fb0813aacf78cb4

## Project differences

- bin/detect no longer requires .wkhtmltopdf-buildpack. The buildpack is
  explicitly listed by the application build configuration and validates
  STACK=heroku-24, Linux amd64, and Ubuntu 24.04 instead.
- bin/compile uses the shared platform validator and retains both
  wkhtmltopdf and wkhtmltoimage, including the packaged C API library until
  runtime dependency checks prove it is unnecessary.
- The build verifies both executable versions, both dynamic dependency graphs,
  and retains the wkhtmltox license text plus package metadata in the runtime.
- The runtime wrappers add the bundled usr/local/lib path only to their child
  process and provide /app/bin/wkhtmltoimage for applications that require a
  stable application-relative image command.
- Tests cover platform detection, wrapper argument/exit-code/environment
  behavior, both ldd graphs, PDF output, and PNG output.
- Project font assets and license texts under fonts/ are copied into the
  self-contained runtime directory. No external font buildpack or .fonts
  directory is required.
- Image verification checks visible glyph pixels independently for
  WenQuanYi Micro Hei Chinese, WenQuanYi Zen Hei Chinese, Krub Thai, and
  Akaya Kanadaka.
- A GitHub Actions Ubuntu 24.04 workflow performs a clean build and keeps the
  generated verification evidence.
- Baseline fixtures and a local-resource policy probe verify default local
  resource blocking while confirming existing tables still render.
- SECURITY.md records the unmaintained wkhtmltox residual risk, trusted-input
  boundary, process isolation, and update response.

The upstream MIT LICENSE file is preserved. These differences are recorded
here instead of rewriting the imported baseline commit.
