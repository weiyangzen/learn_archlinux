# Research: sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/data/usermod.err

Source group: `group-005643-e4eb795b1958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/data/usermod.err`

### Purpose
Captures the expected stderr output for a negative test where `usermod -w` fails to open `/etc/subgid` (simulated open error, `errno 2`).

### Important Symbols / Configuration
- `open FAILURE /etc/subgid 2 ...`
  - Indicates an injected/intercepted `open()` failure on `/etc/subgid` with error code `2` (`ENOENT`).
- `usermod: cannot open /etc/subgid`
  - User-facing error message that the test likely asserts exactly.

### Dependencies
- Depends on shadow test harness behavior that can force syscall/file-open failures.
- Depends on `usermod` emitting stable stderr text for this failure path.
- Implicit dependency on subordinate ID file handling logic (`/etc/subgid`).

### Integration Role
- Acts as a golden-output fixture for this failure test case.
- Verifies error propagation from low-level file-open failure to CLI-visible diagnostics.

### Risks
- Fragile against wording/punctuation changes in `usermod` error strings.
- Locale/i18n differences could break strict string matching if test environment is not fixed.
- If errno formatting or interception logs change, first line assertions may fail.

### Study Notes
- This fixture confirms both:
  - internal fault injection trace (`open FAILURE ...`), and
  - final user error message.
- Useful for mapping expected behavior when subordinate group ID databases are missing/unreadable.

