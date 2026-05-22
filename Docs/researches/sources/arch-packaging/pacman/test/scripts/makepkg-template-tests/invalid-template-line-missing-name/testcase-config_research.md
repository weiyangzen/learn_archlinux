# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-template-line-missing-name/testcase-config

## Purpose
Defines expected harness behavior for the malformed `PKGBUILD` fixture in this test case. It encodes command arguments, expected failure code, and exact stderr/stdout expectations.

## Important Symbols / Config
- `arguments+=()`
  - No extra CLI args are injected for this case.
- `expected_exitcode=255`
  - Declares the parser should fail hard.
- `expected_output` heredoc:
  - `invalid template line: can't find template name`
  - `./makepkg-template-tests/invalid-template-line-missing-name/PKGBUILD:1: # template input;`
- `expected_result` heredoc is empty.
- Uses `IFS="" read -d '' ... <<'EOF'` pattern to preserve exact multiline expectations.

## Dependencies
- Relies on the test harness contract that reads `arguments`, `expected_exitcode`, `expected_output`, and `expected_result` from this shell config.
- Coupled to `PKGBUILD` line content and relative path rendering.

## Integration Role
- Serves as the assertion layer for the `invalid-template-line-missing-name` fixture.
- Ensures regression coverage for both error classification and contextual source-line reporting.

## Risks
- Brittle against harmless wording changes in diagnostics.
- Relative-path prefix (`./makepkg-template-tests/...`) must match harness invocation context.
- Shell read semantics (`read -d ''`) depend on compatible shell behavior in CI/runtime.

## Study Notes
- Empty `expected_result` indicates no transformed output should be produced on parse failure.
- This case verifies strict template-line grammar, not broader PKGBUILD semantics.
