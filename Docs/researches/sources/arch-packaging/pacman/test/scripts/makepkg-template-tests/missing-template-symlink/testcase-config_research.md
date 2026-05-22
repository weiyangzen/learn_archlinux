# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-symlink/testcase-config

## Purpose
Defines expected test-harness behavior for the `missing-template-symlink` scenario: makepkg should fail when a required template cannot be found.

## Important Symbols / Config
- `arguments+=()`: No extra CLI arguments; default invocation path is tested.
- `expected_exitcode=2`: Declares failure code expected from the harnessed command.
- `expected_output` heredoc:
  - `Failed to find template file matching 'perl-module.template'`
  This is the exact diagnostic string asserted by the test.
- `expected_result` heredoc is empty, indicating no success artifact/output is expected.

## Dependencies
- Bash-compatible shell semantics (`IFS`, `read -d ''`, heredoc parsing).
- Test runner that sources `testcase-config` and compares `expected_exitcode`, `expected_output`, and `expected_result`.
- Error text emitted by makepkg/template subsystem for missing templates.

## Integration Role
Provides the assertion contract for the paired fixture `PKGBUILD`. Together they validate that missing template symlink/discovery failures are surfaced with the correct exit code and message.

## Risks
- Brittle coupling to exact error text; minor wording changes can break tests without behavioral regressions.
- Coupling to exit code `2` may fail if upstream error classification changes.
- `read -d ''` usage assumes GNU/bash behavior in the test environment.

## Study Notes
- This config encodes a negative-path test and should remain strict to preserve regression sensitivity.
- If diagnostics are refactored, update this fixture deliberately with changelog context.
- Empty `expected_result` emphasizes that only failure signaling is under test.
