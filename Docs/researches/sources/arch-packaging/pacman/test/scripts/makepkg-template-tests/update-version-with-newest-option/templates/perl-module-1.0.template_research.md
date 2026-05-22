# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-module-1.0.template

## Purpose
Baseline parent template for `perl-module` version `1.0` in `makepkg` template tests. It defines a simple build sequence and a nested include point for `perl-bla`.

## Important Symbols / Config
- Ordered shell lines:
  - `echo "before bla template"`
  - `# template input; name=perl-bla`
  - `echo "after bla template"`
  - `perl Makefile.pl`
  - `make`
  - `make install`
- Nested include directive: `# template input; name=perl-bla`.
- Version encoded by filename (`perl-module-1.0.template`), not by internal marker text.

## Dependencies
- Requires `perl-bla` template to resolve nested input directive.
- Executed in expansion context originating from `PKGBUILD` template block (`name=perl-module; version=1.0`).
- In this specific testcase, it is superseded by symlinked `perl-module.template -> perl-module-1.1.template` when `makepkg -n` chooses newest template.

## Integration Role
Represents the older requested template version in source `PKGBUILD`. Its structure establishes what should be replaced during `-n` update behavior; effectively this file is the control reference for upgrade semantics, even if final expected output comes from `1.1`.

## Risks
- If parser semantics change for `# template input` comments, nested expansion could silently disappear.
- Filename-based versioning can diverge from repository intent if symlink wiring is wrong.

## Study Notes
- Comparing this file with `perl-module-1.1.template` isolates the update delta to one extra echo line.
- Good anchor for verifying backward-compatibility in template syntax.
