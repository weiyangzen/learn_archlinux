# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-key/testcase-config

## Purpose
Defines the expected test harness behavior for the `invalid-key` fixture in `makepkg-template` tests, including exit code and exact output matching.

## Important Symbols / Config
- `arguments+=()`
  - No extra CLI arguments are appended for this test case.
- `expected_exitcode=255`
  - Declares failure is expected and must be fatal-style non-zero return.
- `expected_output` heredoc:
  - Expects message containing `invalid key/value pair`.
  - Expects source location text: `./makepkg-template-tests/invalid-key/PKGBUILD:1: # template input; []³|>=bar;`
- `expected_result` heredoc is empty.
  - Indicates no successful result payload should be produced.

## Dependencies
- Depends on shell test framework conventions used across pacman script tests (variables like `arguments`, `expected_exitcode`, `expected_output`, `expected_result`).
- Coupled to the sibling malformed `PKGBUILD` file and its exact first-line content.

## Integration Role
- Serves as the assertion contract for the `invalid-key` negative parsing test.
- Ensures both control flow (exit code) and user-visible diagnostics are stable.

## Risks
- Brittle by design to exact strings:
  - Parser wording, relative path formatting, or line rendering changes can fail this test without behavioral regression.
  - Locale-sensitive output differences would break strict matching.
- Comment indicates IFS behavior matters for trailing newlines; accidental edits can alter matching semantics.

## Study Notes
- The heredoc + `IFS="" read -d ''` pattern is used to preserve multiline expectations accurately.
- Empty `expected_result` clarifies this is a pure error-path validation case.
