# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/template-without-version/testcase-config

## Purpose
Defines expected harness behavior for the `template-without-version` makepkg template test case, asserting that processing fails with a specific error message.

## Important Symbols / Config
- `arguments+=()`: no extra CLI arguments injected for this case.
- `expected_exitcode=255`: test expects hard failure from makepkg/template processing path.
- `expected_output` heredoc:
  - Exact expected error text:
    `Couldn't detect version for template './makepkg-template-tests/template-without-version/templates/template-without_version.template'`
- `expected_result` heredoc is empty, confirming no normal output artifact is expected.

## Dependencies
- Relies on shared shell-based test harness conventions (variables like `expected_exitcode`, `expected_output`, `expected_result`).
- Binds to this case's fixture paths and template filename; path string must match emitted diagnostic exactly.
- Uses `IFS="" read -d ''` heredoc-loading style expected by neighboring pacman test scripts.

## Integration Role
Serves as the assertion contract for the paired `PKGBUILD` and template fixture. It translates parser failure into deterministic CI checks by pinning both exit status and error message.

## Risks
- Error string matching is brittle; minor wording/path formatting changes upstream can fail the test without semantic regression.
- Relative path in expected output can break if harness working-directory behavior changes.

## Study Notes
- This case validates quality of diagnostics, not just failure status.
- Empty `expected_result` is a useful pattern for negative tests where only stderr/diagnostic pathways matter.
