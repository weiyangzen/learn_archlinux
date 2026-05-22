# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/compose-multiple-template-dirs/templates/package/package-1.template

## Purpose
This template fragment defines an empty `package()` function for makepkg template-composition tests. In the `compose-multiple-template-dirs` scenario, it contributes the package-phase function body while other templates are expected to contribute metadata or additional build script content.

## Important Symbols / Config
- `package() {}`: Minimal shell function declaration used by `makepkg`/`PKGBUILD` semantics.
- No variables, arrays, or conditional logic are present in this file.

## Dependencies
- Depends on the makepkg template test harness under `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/`.
- Implicitly depends on Bash-compatible parsing and `makepkg` expectations for a valid `package()` function in composed template output.

## Integration Role
- Acts as a tiny composable unit in multi-template-directory tests.
- Verifies that template resolution/merge logic can source package-stage content from one directory while other fragments come from different template directories.

## Risks
- Empty function may hide regressions if a test only checks syntax and not behavior of packaging steps.
- If test assertions are weak, this fragment could pass despite incorrect merge ordering (because it is intentionally minimal).

## Study Notes
- File type: ASCII text; size: 13 bytes.
- Content is intentionally minimal to isolate composition mechanics rather than package logic.
