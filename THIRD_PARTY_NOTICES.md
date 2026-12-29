# Third-party notices

## Project buildpack license

The buildpack source retains the upstream MIT license in the repository-root
LICENSE file.

## wkhtmltox

The buildpack downloads the official patched-Qt package:

- Version: wkhtmltox 0.12.6.1-3.jammy_amd64
- SHA-256: 4f723b2691ad8638a9df960e0421d346d7315083e3583a334f33362280ddba15
- Package metadata record: .wkhtmltopdf/wkhtmltox-package.tsv
- Runtime license text: .wkhtmltopdf/licenses/wkhtmltox-license.txt

The buildpack does not relicense wkhtmltox. The license text emitted by the
packaged executable is retained inside the built runtime for inspection.

## Ubuntu Noble packages

Runtime libraries and fonts are downloaded from signed Ubuntu Noble repositories.
No package maintainer scripts are executed. Exact package names, versions,
architectures, archive hashes, and per-file hashes are recorded in:

- .wkhtmltopdf/packages.tsv
- .wkhtmltopdf/packages.sha256
- .wkhtmltopdf/wkhtmltox-package.tsv

Each package remains subject to the license shipped by its Ubuntu source
package. The repository does not remove upstream license or copyright files
from extracted packages.

## Bundled fonts

The project font assets are stored under fonts/files with source, version,
and SHA-256 records in fonts/SOURCES.md. Their license texts and notices are
stored under fonts/licenses and are copied into the built runtime together
with the fonts.
