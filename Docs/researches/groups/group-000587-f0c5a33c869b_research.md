# Group Research: group-000587-f0c5a33c869b

## Scope Summary
This group covers one negative test fixture pair in pacman's `makepkg-template` script tests. Together they validate that template marker `name` values reject invalid characters (specifically `/`) and surface a precise diagnostic with non-zero exit.

## Group-Level Integration Notes
- Test harness: `sources/arch-packaging/pacman/test/scripts/makepkg-template_test.sh` copies testcase directories into a temp workspace, sources each `testcase-config`, then runs `makepkg-template` with the fixture `PKGBUILD`.
- Validation path: parser/validator logic in `sources/arch-packaging/pacman/scripts/makepkg-template.pl.in` enforces allowed template-name chars and emits the expected error text.
- Assertions: TAP checks compare exit code, stderr, and resulting output file against config-defined expectations.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-invalid/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-invalid/testcase-config_research.md`

## Noted Risks Across Group
- Both files are tightly coupled to exact stderr wording and source line number.
- Small fixture formatting changes can shift parser error type and invalidate expectation fidelity.
