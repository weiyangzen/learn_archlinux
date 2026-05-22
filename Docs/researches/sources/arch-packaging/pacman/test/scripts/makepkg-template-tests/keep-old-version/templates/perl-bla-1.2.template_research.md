# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-bla-1.2.template

## Purpose
Tiny nested template payload for `perl-bla` version `1.2` used by makepkg template tests. It provides a deterministic single-line insertion body.

## Important Symbols / Config
- File content: `bla bla`
- Size: `8` bytes
- No variables, no directives, no shell logic.

## Dependencies
- Indirectly selected via template marker `# template input; name=perl-bla` in higher-level templates.
- Symlinked as `perl-bla.template` by keep-old-version testcase setup.

## Integration Role
In `keep-old-version`, `perl-module-1.0.template` references `perl-bla` without an explicit version. Test harness still resolves and expands this `1.2` body while keeping the outer `perl-module` at `1.0`, validating version-retention behavior for the parent template.

## Risks
- Extremely small payload means accidental whitespace/newline edits can break exact expected-result matching.
- If additional `perl-bla-*` versions are introduced, implicit version resolution behavior may become less obvious without explicit assertions.

## Study Notes
- The expected rendered `PKGBUILD` includes:
  - `# template start; name=perl-bla; version=1.2;`
  - literal `bla bla`
  - `# template end;`
- This confirms nested template expansion is active even when parent template version is pinned older.
