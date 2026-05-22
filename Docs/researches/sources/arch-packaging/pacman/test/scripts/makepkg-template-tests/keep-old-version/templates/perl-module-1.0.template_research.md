# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.0.template

## Purpose
Baseline `perl-module` build-fragment template at version `1.0` used to verify keep-old-version behavior in makepkg template expansion.

## Important Symbols / Config
- Key commands in order:
  - `echo "before bla template"`
  - `# template input; name=perl-bla`
  - `echo "after bla template"`
  - `perl Makefile.pl`
  - `make`
  - `make install`
- Size: `120` bytes.
- Notably lacks the `1.1` banner line (`echo "perl-module version 1.1"`).

## Dependencies
- Depends on nested template resolution for `name=perl-bla`.
- Consumed by test harness that emits rendered `PKGBUILD` and compares against expected text.

## Integration Role
Acts as the expected retained version of `perl-module` in `keep-old-version/testcase-config` expected output (`version=1.0`) despite setup symlink pointing `perl-module.template` to `perl-module-1.1.template`. This file proves the engine can preserve an older version selection while still processing nested includes.

## Risks
- Uses an unversioned nested include marker; behavior relies on resolver defaults for matching `perl-bla` versions.
- Command list is shell-fragment style with no guards; test assumptions are textual, not execution-path validated.

## Study Notes
- Central evidence for this testcase is absence of the `1.1` marker line.
- The file forms the canonical older template body used in expected_result comparison.
