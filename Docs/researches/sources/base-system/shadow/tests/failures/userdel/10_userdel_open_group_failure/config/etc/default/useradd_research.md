# Research: sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/config/etc/default/useradd

Source group: `group-005562-120191bbac35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure test suite (`userdel` scenario) that supplies a controlled `etc/default/useradd` file.
- Defines deterministic defaults so account-related behavior is reproducible during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value; useful to ensure code reads configured defaults rather than host defaults.
- `GROUP=10`: default primary group ID when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry inactive grace period.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented knobs:
  - `SKEL` (skeleton directory for new user files)
  - `CREATE_MAIL_SPOOL` (mailbox creation toggle)

**Dependencies**
- Consumed by Shadow tools that parse `/etc/default/useradd` (primarily `useradd`; indirectly relevant to tests that involve user lifecycle operations).
- Relies on parser support for simple `KEY=value` lines and comment handling.

**Integration role in this test area**
- Lives under `tests/failures/userdel/.../config`, so it is part of an isolated filesystem/config snapshot for a negative-path `userdel` test.
- Helps keep test behavior independent from the developer/CI machine’s real `/etc/default/useradd`.

**Risks / edge cases**
- Stale or invalid values (e.g., nonexistent shell, past `EXPIRE`) can intentionally stress parsing/default handling, but may confuse readers if not recognized as fixture data.
- If tests accidentally depend on host config instead of this fixture, results can become non-deterministic.

**Study notes**
- For source tracing, follow where tests mount/copy this config into test root and where Shadow reads `DEFAULT_USERADD` data.
- Compare with neighboring fixtures to identify which keys are varied per failure case vs. baseline defaults.

