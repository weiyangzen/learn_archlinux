# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-symlink/PKGBUILD

## Purpose
This `PKGBUILD` is a minimal test fixture for pacman's `makepkg` template processing tests. It intentionally references a template marker (`perl-module`) that is expected to be missing in this scenario (`missing-template-symlink`).

## Important Symbols / Config
- `pkgname=foo`: Dummy package name for fixture validity.
- `pkgver=1`: Minimal version field to satisfy `PKGBUILD` parsing.
- `build()`: Contains template markers:
  - `# template start; name=perl-module;`
  - `# template end;`
These comments are the core test signal for template lookup.

## Dependencies
- `makepkg` template parsing logic that scans template marker comments inside functions.
- Template discovery mechanism for `perl-module.template`.
- Companion test config file (`testcase-config`) that defines expected failure behavior.

## Integration Role
Acts as the source artifact consumed by the makepkg test harness under `test/scripts/makepkg-template-tests`. The harness executes makepkg/template logic against this file and verifies that missing template resolution is handled as an error.

## Risks
- Test is tightly coupled to marker comment syntax; parser changes can invalidate fixture behavior.
- Hardcoded template name (`perl-module`) assumes stable naming conventions in template lookup code.
- Minimal metadata may hide unrelated parser regressions because the fixture is intentionally sparse.

## Study Notes
- The fixture is designed to fail, not to build.
- The meaningful payload is entirely in the template marker comments, not in packaging logic.
- This file should be interpreted alongside `testcase-config` to understand expected outcomes.
