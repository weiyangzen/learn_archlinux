# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-invalid/PKGBUILD

## Purpose
Minimal PKGBUILD fixture used by `makepkg-template_test.sh` to verify that `makepkg-template` rejects invalid template `name` charset values.

## Important Symbols / Config
- `pkgname=foo`, `pkgver=1`: baseline package metadata; not the focus of this test.
- `build()` function body includes:
  - `# template start; name=foo/`
  - `# template end;`
- The `/` in `name=foo/` is the intentional invalid character that should trigger parser validation failure.

## Dependencies
- Consumed by `sources/arch-packaging/pacman/test/scripts/makepkg-template_test.sh` via `-p <PKGBUILD>`.
- Parsed by `sources/arch-packaging/pacman/scripts/makepkg-template.pl.in`, where name validation enforces allowed chars `[:alnum:]+_.@-`.
- Expected behavior is asserted by sibling `testcase-config` in the same directory.

## Integration Role
Acts as the negative-input artifact for the `name-charset-invalid` testcase directory under the makepkg-template script test suite. The harness copies this tree to a temp dir and runs one TAP testcase that checks exit code, stderr, and generated output file content.

## Risks / Fragility
- Line-sensitive stderr expectation: the expected diagnostic includes `PKGBUILD:5`; adding/removing lines above the marker breaks the test.
- Marker syntax-sensitive fixture: small formatting changes around `# template start` can shift the failure mode from charset validation to marker parse failure.

## Study Notes
- This fixture isolates charset validation by keeping the rest of PKGBUILD intentionally simple.
- The invalid char choice (`/`) is useful because it is clearly outside the documented allowed set.
