# Research: sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/data/userdel.err

Source group: `group-005559-e2106777649e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/data/userdel.err`

**Purpose**
- Captures the expected stderr/log output for a negative test where `userdel` fails to open `/etc/shadow`.

**Important symbols / configuration cues**
- `open FAILURE /etc/shadow 2 ...`: indicates an injected or observed `open()` failure with error code `2` (`ENOENT`, “No such file or directory”).
- `userdel: cannot open /etc/shadow`: user-facing diagnostic that the test likely asserts verbatim.

**Dependencies**
- Depends on `userdel` behavior from the `shadow` suite and test harness machinery that simulates or triggers file-open failure.
- Implicit dependency on libc/errno semantics (`2` mapping to `ENOENT`).

**Integration role**
- Acts as a golden output fixture for test case `09_userdel_open_shadow_failure`.
- Validates that low-level file-open failure is surfaced as a stable, human-readable error message.

**Risks / fragility**
- String-level matching is brittle: wording, path formatting, or localization changes can break tests without behavioral regression.
- Errno rendering (`2`) may vary if harness/environment changes failure mode.
- Assumes `/etc/shadow` path remains hardcoded in this scenario.

**Study notes**
- Useful for tracing error-propagation path: syscall/open failure -> `userdel` diagnostic.
- When reviewing adjacent tests, check whether they assert exact text vs pattern matching to reduce false failures.


