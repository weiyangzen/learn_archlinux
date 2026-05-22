# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/PKGBUILD

## Purpose
Defines the fixture `PKGBUILD` for the `keep-old-version` makepkg-template test. It exercises behavior where template markers already pin explicit versions and should not be upgraded to newer template symlink targets.

## Important Symbols / Config
- `pkgname=foo`, `pkgver=1`: minimal package metadata so the file parses as a PKGBUILD-style input.
- `build()` function carries nested template markers:
  - Outer marker: `# template start; name=perl-module; version=1.0;`
  - Inner marker: `# template start; name=perl-bla; version=1.2;`
- Body includes literal lines (`bla bla`, `perl Makefile.pl`, `make`, `make install`) that match old-version template expansion output.

## Dependencies
- makepkg template parser that recognizes `# template start`/`# template end` blocks and `name`/`version` keys.
- Companion `testcase-config` for expected exit code and expected transformed result.
- Fixture templates in the same scenario directory (`templates/perl-module-1.0.template`, `templates/perl-module-1.1.template`, `templates/perl-bla-1.2.template`).

## Integration Role
Acts as the primary input artifact consumed by pacman test scripts under `test/scripts/makepkg-template-tests`. In this scenario, the expected result equals the current content, proving that pinned version markers remain unchanged even when a newer default template symlink exists.

## Risks
- Strict coupling to marker syntax and whitespace; parser format changes can break the scenario.
- Nested markers increase brittleness if template block parsing order changes.
- Because the expected output is unchanged, accidental edits to fixture text can silently redefine test intent.

## Study Notes
- This file represents an idempotence/regression guard: explicit `version=` annotations should win over mutable default template links.
- The test stresses precedence rules between explicit inline version pins and filesystem symlink-based defaults.
