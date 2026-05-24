# Research: sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/data/pwunconv.err

Source group: `group-005458-4a9cc6dc57f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/data/pwunconv.err`

**Purpose**
- Golden stderr fixture for a negative test case where `pwunconv` fails to open `/etc/shadow`.
- Captures expected user-visible diagnostics for the `open_shadow_failure` scenario.

**Important symbols / configuration**
- Literal lines in fixture:
  - `open FAILURE /etc/shadow 0 ...`
  - `pwunconv: cannot open /etc/shadow`
- Implies test harness injects or simulates an `open()` failure on `/etc/shadow` (likely errno `0` in this specific scripted fault path).

**Dependencies**
- Consumed by shadow test infrastructure for `pwunconv` failure tests.
- Behavior depends on exact stderr formatting from `pwunconv` binary and fault-injection/test wrapper output.

**Integration role**
- Acts as expected output baseline in regression testing.
- Verifies both low-level fault marker (`open FAILURE ...`) and end-user error message are emitted.

**Risks**
- Brittle to message text changes (localization, punctuation, wording updates).
- Potential platform/toolchain variance if stderr formatting differs.
- `errno 0` in fixture may be surprising; if runtime behavior changes to real errno text, fixture could fail.

**Study notes**
- Keep this fixture synchronized with `pwunconv` error-path messaging changes.
- If tests fail only on wording, inspect whether behavior regressed or only string output changed.
- Useful anchor for tracing how the test harness simulates `/etc/shadow` open failures.

