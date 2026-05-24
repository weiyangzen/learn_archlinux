# Research: sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/data/chage.err

Source group: `group-005177-3e0f149f0dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chage/02_chage_openRO_passwd_failure/data/chage.err`

### Purpose
Expected stderr fixture for a negative test of `chage` when `/etc/passwd` cannot be opened (read-only/open failure path).  
The content captures the error flow the test harness should observe.

### Important symbols / configuration
- `open FAILURE /etc/passwd 0 ...`
  - Likely a harness-injected failure trace for an `open()` call on `/etc/passwd` with fd/result marker `0` context from the fault injector.
- `chage: cannot open /etc/passwd`
  - User-facing `chage` error message that the test validates.

### Dependencies
- Depends on test harness behavior that simulates syscall/file-open failure and emits the `open FAILURE ...` line.
- Depends on `chage` binary emitting this exact or sufficiently matching error text to stderr.

### Integration role
- Serves as golden output data for regression testing in:
  - `tests/failures/chage/...openRO_passwd_failure`
- Ensures failure handling and diagnostics remain stable when passwd access is blocked.

### Risks
- Brittle matching risk if message wording, localization, path formatting, or harness trace format changes.
- Environment risk if tests run under locales other than expected (message text drift).
- Potential false failures if stderr includes extra context not represented here.

### Study notes
- Verify whether comparison is exact match vs pattern/substring; exact matching increases maintenance cost.
- Check surrounding test driver for locale pinning (`LC_ALL=C`) and stderr normalization.
- Confirm whether both lines are required assertions or only the final `chage:` line is semantically critical.

