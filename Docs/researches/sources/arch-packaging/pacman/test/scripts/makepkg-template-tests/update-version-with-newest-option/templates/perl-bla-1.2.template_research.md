# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-bla-1.2.template

## Purpose
Minimal nested template payload used by pacman `makepkg` template-expansion tests. It provides deterministic content (`bla bla`) when the parent `perl-module` template invokes `# template input; name=perl-bla`.

## Important Symbols / Config
- Literal body: `bla bla` (single line, 8-byte ASCII file including newline).
- File naming convention encodes template identity and version: `perl-bla-1.2.template`.

## Dependencies
- Consumed by template processor in `makepkg` test flow; no direct shell commands or variables inside this file.
- Selected via symlink setup in `.../update-version-with-newest-option/testcase-config`:
  - `perl-bla.template -> perl-bla-1.2.template`
- Triggered by parent template `perl-module-*` through `# template input; name=perl-bla`.

## Integration Role
Acts as the child template inserted into the expanded `PKGBUILD` body. In this scenario it validates that `-n` (newest option) can update the parent template while preserving correct nested-template insertion and version annotation in the final expansion.

## Risks
- Extremely terse content means semantic regressions in nested expansion could be masked if tests only assert presence of `bla bla`.
- Any rename/version drift between symlink target and expected expanded marker (`version=1.2`) can cause brittle failures.

## Study Notes
- This file is data-only; behavior comes from surrounding test harness and `makepkg` template parser.
- Useful as a sentinel payload for debugging nested-template resolution order.
