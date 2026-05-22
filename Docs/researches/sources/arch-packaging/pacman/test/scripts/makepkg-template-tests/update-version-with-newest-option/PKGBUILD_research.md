# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/PKGBUILD

## Purpose
This file is a minimal PKGBUILD fixture used as test input for the `makepkg-template` test case `update-version-with-newest-option`. It provides a baseline template marker (`perl-module` at `version=1.0`) that the test expects to be upgraded.

## Important Symbols and Config
- `pkgname=foo`: placeholder package identity for the fixture.
- `pkgver=1`: fixed version value used across input and expected output.
- `build()` function: holds template marker comments that drive substitution.
- `# template start; name=perl-module; version=1.0`: key selector for template resolution and version update behavior.
- `# template end;`: closes the template section and defines replacement boundaries.

## Dependencies
- Consumed by the pacman test harness in `test/scripts/makepkg-template-tests`.
- Depends on external template files and symlink setup from sibling `testcase-config` (`templates/perl-module*.template`, `templates/perl-bla*.template`).
- Relies on comment-marker syntax expected by `makepkg-template` parser.

## Integration Role
Acts as the pre-transform input. Under `-n` (`--newest`) mode, the harness expects this marker to update from `perl-module` `1.0` to `1.1`, including insertion of nested `perl-bla` template content defined by newer templates.

## Risks and Edge Cases
- Highly format-sensitive: spacing or punctuation changes in template markers can break parser matching.
- Not a full production PKGBUILD; using it outside the harness may fail packaging validation.
- Template expansion assumptions are implicit; fixture correctness depends on external template files staying consistent.

## Study Notes
- Compare directly against `testcase-config` `expected_result` to understand transformation contract.
- This fixture demonstrates version bump + nested template expansion, not full package build semantics.
