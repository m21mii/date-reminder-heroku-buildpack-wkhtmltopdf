# Upstream synchronization checklist

1. Record the previous and candidate upstream commit SHAs and review
   git diff <previous> <candidate>.
2. Confirm the wkhtmltox package version, download URL, and SHA-256 are still
   expected and that the package contains both PDF and image executables.
3. Run the platform and wrapper unit tests:

       bash test/run-unit-tests.sh

4. In a clean Ubuntu 24.04 environment with no system wkhtmltox installation,
   run detect, compile, smoke, and image verification:

       mkdir -p test-output/app test-output/cache test-output/env test-output/results
       STACK=heroku-24 bin/detect test-output/app
       STACK=heroku-24 bin/compile test-output/app test-output/cache test-output/env
       test/smoke test-output/app test-output/results
       python3 test/verify-image.py test-output/results

5. With Poppler installed, verify the PDF content and embedded fonts:

       python3 test/verify-pdfs.py

6. Confirm verify-image.py reports visible dark glyphs in all four bands of
   test-output/results/font-scripts.png, then inspect that image and
   test-output/results/preview.png for missing glyph boxes or layout errors.
7. Confirm packages.tsv, packages.sha256, wkhtmltox-package.tsv, and
   licenses/wkhtmltox-license.txt are present in the compiled app directory.
8. Verify failure cleanup: interrupted or failed compilation removes its
   temporary .wkhtmltopdf-build.* directory, and a nonzero image-command exit
   is propagated to the caller.
9. Review git diff <project-baseline> HEAD -- PROJECT_CHANGES.md and update
   the project difference list before moving the pinned production reference.

The Ubuntu 24.04 GitHub Actions run is the current executable regression
record. Its artifact contains PDF/PNG outputs, ldd reports, font matches,
package metadata, and license evidence.
