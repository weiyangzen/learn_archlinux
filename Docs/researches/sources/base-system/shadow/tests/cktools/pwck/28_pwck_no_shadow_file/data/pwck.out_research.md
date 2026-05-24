# Research: sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/data/pwck.out

Source group: `group-005015-8e5469654be9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/data/pwck.out`

### Purpose
Golden output fixture for a `pwck` test case (`28_pwck_no_shadow_file`). It captures the exact diagnostics and prompts expected when checking passwd data with duplicate entries and account/path issues, while no shadow file is present.

### Important Symbols / Configuration
- Repeated diagnostic: `duplicate password entry`
- Interactive prompt lines:
  - `delete line 'foo:pass:1000:1000::/home/foo:/bin/sh'? No`
  - `delete line 'foo:pass:1001:1000::/tmp:/bin/sh'? No`
- Account validation errors:
  - Missing home directory: `'/home/foo' does not exist`
  - Invalid shell/program: `'/bin/shs' does not exist`
- Final state marker: `pwck: no changes`

### Dependencies
- `pwck` behavior/output format from the `shadow` toolset.
- Test input passwd/shadow fixture data for this case (not shown here).
- Likely interactive-answer harness that feeds `No` to deletion prompts.

### Integration Role
Acts as expected stdout for regression testing. Confirms that `pwck`:
1. Detects duplicates and account field issues,
2. Prompts for corrective deletion,
3. Leaves files unchanged when user answers `No`,
4. Reports `no changes` at the end.

### Risks
- High brittleness to exact wording/punctuation/order in upstream `pwck` output.
- Locale-dependent output could break matching if tests are not forced to `C` locale.
- Interactive prompt formatting changes may cause false test failures.
- Path-dependent checks (`/home/foo`, `/bin/shs`) assume deterministic test environment setup.

### Study Notes
- This fixture validates both diagnostics and decision flow (prompt + refusal), not just error detection.
- The “no shadow file” context likely ensures `pwck` still validates passwd-side integrity independently.

