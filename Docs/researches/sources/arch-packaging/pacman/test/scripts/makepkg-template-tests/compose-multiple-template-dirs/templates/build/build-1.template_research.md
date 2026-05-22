# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/compose-multiple-template-dirs/templates/build/build-1.template

## Purpose
Defines a minimal `build` template fragment used by pacman `makepkg` template-composition tests, specifically for scenarios that compose multiple template directories.

## Important symbols / config
- `build() {}`: an empty Bash function definition.

## Dependencies
- Bash function syntax parsing in template ingestion logic.
- Upstream test harness under `makepkg-template-tests` that loads/merges template files.

## Integration role
- Acts as one composable input in `compose-multiple-template-dirs` test fixtures.
- Validates that a `build` function fragment can be discovered/merged without requiring function body content.

## Risks
- Empty function may hide behavioral issues if tests only assert existence, not execution effects.
- Fragile if template parser changes whitespace/function-format expectations.

## Study notes
- File is ASCII text, 11 bytes.
- Single line content keeps fixture intentionally minimal to isolate composition behavior.
