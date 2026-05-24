# Research: sources/base-system/util-linux/tests/expected/chfn/input-illegal-passwd-chars

Source group: `group-009306-382162b383f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/chfn/gecos`

- **Purpose**: Golden output for a `chfn` test that verifies GECOS/finger-field updates in `/etc/passwd`-style records.
- **Important symbols/configuration**:
  - User fixture: `testuser_chfn_test` with UID/GID `9899`.
  - Initial passwd entry has empty GECOS field (`::` between gid and home).
  - Final passwd entry expects `test_gecos,none,111,222` in GECOS.
  - Expected CLI text includes:
    - `Changing finger information for ...`
    - `Finger information changed.`
  - Sequence shows two change operations before final verification.
- **Dependencies**:
  - `chfn` behavior and prompt/output strings.
  - Test harness/user-fixture initialization (`Initialize user` line).
  - Parsing/serialization of passwd-formatted lines.
- **Integration role**: Acts as regression oracle for `util-linux` `chfn` functional tests, ensuring both user-visible output and persisted account metadata updates stay stable.
- **Risks**:
  - Fragile against localized output or wording changes.
  - Hard-coded UID/GID may fail if fixture generation changes.
  - Output-order sensitivity can cause false negatives if harness logging changes.
- **Study notes**:
  - Confirm which test script drives the two consecutive changes and why both are required.
  - Check whether locale is forced in test environment (`LC_ALL=C`) to stabilize message text.
  - Verify how passwd backend is mocked/isolated from host system.

### `sources/base-system/util-linux/tests/expected/chfn/input-illegal-passwd-chars`

- **Purpose**: Expected result for a `chfn` input-validation case involving illegal passwd characters.
- **Important symbols/configuration**:
  - Sole expected token: `ok`.
  - Implies pass/fail is encoded minimally by harness, not by detailed `chfn` output.
- **Dependencies**:
  - Upstream test harness convention where `ok` means validation test passed.
  - Input sanitizer rules for forbidden passwd characters (exact set not present in this file).
- **Integration role**: Provides a compact oracle for negative-input validation, likely confirming rejection/handling of disallowed characters without crash/regression.
- **Risks**:
  - Very low observability; does not document which characters were tested or exact error path.
  - Can mask behavioral drift if harness still prints `ok` despite altered diagnostics.
- **Study notes**:
  - Locate paired test driver/input file to identify exact illegal characters and expected rejection semantics.
  - Consider whether additional expected diagnostics should be asserted for stronger coverage.

### `sources/base-system/util-linux/tests/expected/chfn/input-too-long`

- **Purpose**: Expected result for a `chfn` boundary test where input exceeds allowed length.
- **Important symbols/configuration**:
  - Sole expected output: `ok`.
  - Indicates harness-level success marker for overlong-input handling.
- **Dependencies**:
  - `chfn` field-length checks (likely GECOS or related input limits).
  - Test harness pass token convention.
- **Integration role**: Guards against regressions in length validation logic and possibly against buffer-handling issues.
- **Risks**:
  - Minimal expected output gives little detail on whether truncation, rejection, or specific error messaging occurred.
  - Potential silent behavior changes may not be caught if only `ok` is asserted.
- **Study notes**:
  - Inspect associated test script to determine exact length thresholds and intended behavior.
  - Cross-check against documented passwd/GECOS limits to ensure test expectations match spec.

