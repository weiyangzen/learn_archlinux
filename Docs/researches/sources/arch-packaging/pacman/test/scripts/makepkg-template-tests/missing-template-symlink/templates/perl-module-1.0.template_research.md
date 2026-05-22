# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-symlink/templates/perl-module-1.0.template

## Purpose
This file is a negative-test fixture in pacman's `makepkg` template test suite. Its content (`this should not be included`) acts as a sentinel proving that a version-suffixed template filename is not selected when the test requests the base template name `perl-module`.

## Important Symbols / Config
- File type: ASCII text fixture.
- Size: 28 bytes.
- Literal payload: `this should not be included`.
- Naming pattern: `perl-module-1.0.template` (version-qualified template filename).

## Dependencies
- Consumed indirectly by the makepkg template-resolution test harness under:
  - `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-symlink/`
- Related local fixtures/config used by the same test case:
  - `PKGBUILD` and `pkgbuild` include a template block requesting `name=perl-module`.
  - `testcase-config` expects failure: `Failed to find template file matching 'perl-module.template'` with exit code `2`.

## Integration Role
Within the `missing-template-symlink` scenario, this file verifies that makepkg does not treat `perl-module-1.0.template` as a valid substitute for `perl-module.template`. If template lookup incorrectly falls back to versioned names or broken symlink handling, the sentinel text could leak into generated output and the test would stop failing as expected.

## Risks
- Renaming this file to the exact expected name (or altering harness behavior) can invalidate the negative test.
- Changing sentinel text reduces diagnostic clarity when debugging accidental inclusion.
- Deleting the file may weaken coverage for ambiguous template-name matching paths.

## Study Notes
- This fixture is intentionally "present but wrong" for the requested template key.
- The directory name `missing-template-symlink` and expected failure message indicate regression protection around missing-template resolution semantics.
