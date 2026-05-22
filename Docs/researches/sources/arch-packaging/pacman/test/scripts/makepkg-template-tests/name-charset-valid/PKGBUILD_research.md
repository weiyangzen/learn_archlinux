# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-valid/PKGBUILD

## Purpose
Minimal `PKGBUILD` fixture used by pacman/makepkg template tests to verify that template names containing extended valid characters are accepted and expanded.

## Important Symbols / Config
- `pkgname=foo`, `pkgver=1`: baseline package identity used by test harness.
- `build()`: contains a template marker block:
  - `# template start; name=foo@-_.+a`
  - `# template end;`
- `make install`: placeholder command expected to be replaced by template expansion output in test expectations.

## Dependencies
- Consumed by makepkg test harness scripts under `test/scripts`.
- Relies on external template files selected by testcase setup (symlinked names with `foo@-_.+a`).
- Shell parsing compatibility for template marker comments.

## Integration Role
Acts as the input artifact for the `name-charset-valid` case, proving parser support for template identifier characters `@`, `-`, `_`, `.`, and `+` within the `name=` field.

## Risks
- Highly whitespace- and comment-format-sensitive: marker syntax changes can break detection.
- Uses dummy command (`make install`), so semantic failures in real build logic are not exercised.

## Study Notes
This fixture is intentionally tiny: most behavior is validated indirectly via `testcase-config` expected transformed output rather than by package build success.
