# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-template-line-unknown-marker/testcase-config

## Purpose
Defines expected behavior for the negative template-marker test: `makepkg` should fail with a specific error message and exit code when encountering an unknown marker.

## Important Symbols / Config
- `arguments+=()`: no extra CLI args for this test.
- `expected_exitcode=255`: test asserts hard failure.
- `expected_output` heredoc:
  - `Unknown template marker 'boom'`
  - `./makepkg-template-tests/invalid-template-line-unknown-marker/PKGBUILD:5: # template boom; name=test`
- `expected_result` heredoc is empty: no generated artifact/output expected.
- `IFS="" read -d '' ...`: preserves exact heredoc formatting for strict output matching.

## Dependencies
- Read by shared pacman script test harness that evaluates `expected_exitcode`, `expected_output`, and `expected_result`.
- Tightly coupled to sibling fixture `PKGBUILD` contents and path.

## Integration Role
Provides assertion contract for the fixture-driven parser failure test, ensuring the error type, message text, and source location are stable.

## Risks
- Fragile against message wording/path-prefix/line-number changes in upstream `makepkg`.
- Shell heredoc/IFS semantics are sensitive; small formatting edits can cause false negatives.

## Study Notes
- Explicit path in expected output indicates tests likely run from a deterministic working directory structure.
- Empty `expected_result` confirms the test scope is parser diagnostics, not package build stages.
