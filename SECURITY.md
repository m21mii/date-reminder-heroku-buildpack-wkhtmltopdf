# Security and residual risk

## Unmaintained rendering engine

wkhtmltox 0.12.6.1 is no longer maintained and does not receive new upstream
security fixes. Pinning its package URL and SHA-256 provides reproducible
provenance, not vulnerability remediation.

This buildpack is currently retained to preserve the existing Java reminder
rendering contract. Removing or replacing the rendering engine remains the
long-term preferred risk reduction.

## Input boundary

- Use only trusted HTML constructed by the application.
- Do not pass arbitrary user-supplied URLs as image-command input.
- Keep the generated HTML self-contained; local and remote resource access is
  unnecessary for the existing reminder table pipeline.
- Treat a rendering failure as a failed reminder delivery; do not retry an
  unknown external side effect blindly.

## Local resource policy

The runtime wrapper does not add --enable-local-file-access. CI generates a
table with a relative local image using default arguments and verifies that
the table renders while the red local-resource probe is absent. A second
control run explicitly enables local access only to prove the probe can be
detected; that flag is not used by the shipped wrapper.

## Process and dependency isolation

- The buildpack rejects Heroku Stack and operating-system combinations other
  than STACK=heroku-24 on Ubuntu 24.04 amd64.
- wkhtmltox and Noble runtime dependencies are installed under the app
  directory without running package maintainer scripts.
- Library and font environment variables are scoped to the wkhtmltox wrapper
  child process and are not exported globally.
- Package versions, archive hashes, wkhtmltox package metadata, and license
  text are retained in the runtime for audit.

## Update response

Before changing the pinned upstream or wkhtmltox package, follow
UPSTREAM_SYNC_CHECKLIST.md and repeat the platform, dependency, default local
resource, PDF, PNG, font-script, and failure-cleanup checks.
