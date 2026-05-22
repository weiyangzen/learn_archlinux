# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/templates/perl-module-1.1.template

## Purpose
Newer parent template variant (`1.1`) used to validate `makepkg` `--newest` (`-n`) behavior. It should replace `1.0` content during template refresh.

## Important Symbols / Config
- Added version-identifying line: `echo "perl-module version 1.1"`.
- Retains core build and nested include sequence from `1.0`:
  - pre-include echo
  - `# template input; name=perl-bla`
  - post-include echo
  - `perl Makefile.pl`, `make`, `make install`
- Filename version token: `perl-module-1.1.template`.

## Dependencies
- Depends on availability of nested `perl-bla` template for include directive.
- Activated through testcase symlink in `testcase-config`:
  - `perl-module.template -> perl-module-1.1.template`
- Consumed by `makepkg` template engine when processing `PKGBUILD` block for `name=perl-module` under `-n` mode.

## Integration Role
Provides the expected expanded parent content in `update-version-with-newest-option/expected_result`. It demonstrates that newest-template resolution updates both template body and emitted template start marker to `version=1.1` while still nesting `perl-bla` `1.2` correctly.

## Risks
- Test depends on exact echo text; minor wording changes can break assertions without functional regressions.
- Coupled to symlink setup order in test harness; mislinked template name can invalidate upgrade-path coverage.

## Study Notes
- Delta vs `1.0` is intentionally small, making this a focused regression probe for version-update mechanics.
- Useful for debugging whether failures are in selection logic (`-n`) or nested expansion logic.
