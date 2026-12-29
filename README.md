# Project-maintained wkhtmltox buildpack

A classic Heroku-24 buildpack for applications that need wkhtmltopdf and wkhtmltoimage.
It installs both executables, their runtime libraries, and fonts inside the app directory without root access.

## Use

List this buildpack explicitly before the application language buildpack.
No application marker file is required because this project buildpack validates the target platform itself.

    https://github.com/m21mii/date-reminder-heroku-buildpack-wkhtmltopdf#FULL_COMMIT_SHA

Always use a reviewed full commit SHA that is available from the public mirror.
The buildpack accepts only STACK=heroku-24, Ubuntu 24.04, and Linux amd64.

Successful builds provide:

- $HOME/.wkhtmltopdf/bin/wkhtmltopdf and $HOME/.wkhtmltopdf/bin/wkhtmltoimage
- /app/bin/wkhtmltoimage for applications using an application-relative image command
- WKHTMLTOPDF_PATH and WKHTMLTOIMAGE_PATH profile variables
- package metadata, Noble archive hashes, and wkhtmltox license text under $HOME/.wkhtmltopdf

The wrappers set library, font, and cache paths only for their child process.
They do not export LD_LIBRARY_PATH globally and do not install into /usr/local/bin.

## Requirements and packages

- Ubuntu 24.04, Linux amd64, STACK=heroku-24.
- Bash, curl, APT, dpkg-deb, sha256sum, ldd, awk, and the Ubuntu archive keyring.
- At least 512 MiB free for temporary files and buildpack output.

The buildpack downloads wkhtmltox 0.12.6.1-3.jammy_amd64 and verifies SHA-256:

    4f723b2691ad8638a9df960e0421d346d7315083e3583a334f33362280ddba15

Both patched-Qt executables are retained. The packaged C API library remains in the runtime bundle and is allowed only when dependency verification shows that a binary resolves it.
Noble packages are downloaded from signed Ubuntu indexes and extracted without running maintainer scripts.
Package versions and hashes are recorded in packages.tsv and packages.sha256.

Project fonts are copied directly into the runtime under
usr/share/fonts/truetype/project, inside the same .wkhtmltopdf directory.
They include WenQuanYi Micro Hei and Zen Hei for Chinese, Krub for Thai,
and Akaya Kanadaka for Kannada. Sources, versions, hashes, copyright
notices, and full license texts are under fonts/.

## Verification

The GitHub Actions workflow runs on ubuntu-24.04 and performs a clean compile, dependency closure checks, PDF generation, and PNG generation.
Artifacts include LDD results, package metadata, license text, and generated PDF/PNG evidence.

Manual verification on Ubuntu 24.04:

    mkdir -p test-output/app test-output/cache test-output/env test-output/results
    STACK=heroku-24 bin/detect test-output/app
    STACK=heroku-24 bin/compile test-output/app test-output/cache test-output/env
    test/smoke test-output/app test-output/results
    python3 test/verify-image.py test-output/results
    python3 test/verify-pdfs.py

The PDF verifier requires Poppler tools.

## Maintenance

- [Project changes from upstream](PROJECT_CHANGES.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Security and residual risk](SECURITY.md)
- [Upstream synchronization checklist](UPSTREAM_SYNC_CHECKLIST.md)

## Limitations

wkhtmltox is no longer maintained. Render only trusted HTML.
Version 0.12.6 blocks local resources by default; do not add --enable-local-file-access unless the application explicitly requires and permits it.
The bundled project fonts cover the tested Chinese, Thai, and Kannada samples.
Emoji coverage is not included.
Rendering can differ across runtime and font updates, so representative documents must be checked before changing the pinned commit.
