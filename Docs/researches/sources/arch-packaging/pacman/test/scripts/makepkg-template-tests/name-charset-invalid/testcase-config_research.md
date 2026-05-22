# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-invalid/testcase-config

## Purpose
Defines expected test harness behavior for the `name-charset-invalid` fixture when `makepkg-template` processes a PKGBUILD containing an invalid template name.

## Important Symbols / Config
- `arguments+=()`: no extra CLI flags; exercises default code path.
- `expected_exitcode=255`: expects hard parser/validation failure.
- `expected_output` heredoc asserts exact stderr text:
  - `invalid chars used in name 'foo/'. allowed: [:alnum:]+_.@-`
  - source location line: `./makepkg-template-tests/name-charset-invalid/PKGBUILD:5: # template start; name=foo/`
- `expected_result` is empty, implying no transformed PKGBUILD output should be written.

## Dependencies
- Sourced by `run_test()` in `sources/arch-packaging/pacman/test/scripts/makepkg-template_test.sh`.
- Relies on shell variables consumed by TAP checks: `expected_exitcode`, `expected_output`, `expected_result`, and optional `arguments`.
- Diagnostic string is coupled to `makepkg-template.pl.in` validation message wording.

## Integration Role
Serves as the assertion contract for this testcase in the suite. It converts fixture intent into TAP-verifiable expectations for process status, stderr stream, and output artifact.

## Risks / Fragility
- Extremely message-fragile: any punctuation/wording change in parser diagnostics fails this test.
- Path and line-number coupling (`./makepkg-template-tests/...:5`) can fail if harness path normalization or fixture line layout changes.
- Locale dependence is mitigated by harness forcing `LC_ALL=C`; removing that would make message matching brittle across locales.

## Study Notes
- Pattern mirrors `testcase-config-template` used across sibling tests, so this file documents the canonical per-test contract shape.
- Empty `expected_result` confirms failure occurs before successful template expansion/write.
