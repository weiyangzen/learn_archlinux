# Group Research Trace: group-000592-86f7e09b8348

## Group Summary
This group covers one `makepkg-template` fixture input and its testcase harness config for the `update-version-with-newest-option` scenario in pacman's test suite. Together they define and verify newest-version template substitution (`-n`) and nested template expansion behavior.

## Cross-File Integration Notes
- `PKGBUILD` provides a minimal pre-transform marker state (`perl-module` `1.0`).
- `testcase-config` sets newest-version mode, maps generic template names to newest versioned templates via symlinks, and provides exact expected transformed output (`perl-module` `1.1` plus nested `perl-bla` `1.2`).
- Validation is strict and text-oriented, which is useful for regression detection but sensitive to formatting/logging drift.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/testcase-config_research.md`
