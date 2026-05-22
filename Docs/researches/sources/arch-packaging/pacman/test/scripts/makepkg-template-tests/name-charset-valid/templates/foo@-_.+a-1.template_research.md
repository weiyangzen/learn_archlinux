# Research: `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-valid/templates/foo@-_.+a-1.template`

## Purpose
This file is a minimal template fixture used by `makepkg-template-tests` to verify that template filenames containing special but allowed characters (`@ - _ . +`) are accepted by the template parser and selection logic.

## Important Symbols / Config
- Filename: `foo@-_.+a-1.template`
- Parsed name/version pattern implied by suite conventions:
  - Template base name: `foo@-_.+a`
  - Template version suffix: `1`
- File content (exact): `42 cookies\n`
- Content role: payload body used for expansion/assertion, while the filename primarily drives charset validation behavior.

## Dependencies
- Consumed by the `pacman` repository test harness under:
  - `test/scripts/makepkg-template-tests/name-charset-valid/`
- Coupled with sibling files in the same testcase directory:
  - `PKGBUILD`
  - `testcase-config`
- Depends on makepkg template discovery rules that scan `templates/*.template` and parse `<name>-<version>.template` forms.

## Integration Role
- Acts as positive-control data for the `name-charset-valid` scenario.
- Helps enforce that allowed punctuation in template names does not trigger invalid-name rejection.
- Supports regression protection for template filename charset handling in packaging workflow tests.

## Risks
- Very small fixture with implicit semantics; meaning is mostly encoded in path and filename, not content.
- If parser rules change (e.g., tightened charset or altered name/version splitting), this fixture may fail unexpectedly without obvious signal from content itself.
- Non-descriptive payload (`42 cookies`) could obscure intent if read without testcase context.

## Study Notes
- This is a text fixture, not executable logic.
- Validation focus is the filename charset and template recognition pipeline, not template syntax complexity.
- For debugging failures, inspect `name-charset-valid/testcase-config` first, then compare against `name-charset-invalid` sibling testcase behavior.
