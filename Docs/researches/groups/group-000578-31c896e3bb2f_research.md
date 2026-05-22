# Group Research Trace: group-000578-31c896e3bb2f

## Scope
Worker slot `11` analyzed two manifest-listed source files under pacman `makepkg` template tests for invalid unknown marker handling.

## Group Summary
This group captures a focused negative test scenario:
- A deliberately malformed template marker (`boom`) is embedded in a PKGBUILD fixture.
- Companion test config asserts `makepkg` exits with code `255` and emits precise parser diagnostics including source path and line number.
- Together they validate strict template marker validation and stable error reporting behavior in the pacman script test suite.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-template-line-unknown-marker/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-template-line-unknown-marker/testcase-config_research.md`
