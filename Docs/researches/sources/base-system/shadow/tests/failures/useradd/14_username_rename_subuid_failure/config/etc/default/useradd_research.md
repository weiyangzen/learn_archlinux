# Research: sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/config/etc/default/useradd

Source group: `group-005517-a4a3eea2d927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/14_username_rename_subuid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a **failure-path** scenario (`14_username_rename_subuid_failure`).  
It supplies deterministic `/etc/default/useradd` values so the test can validate behavior under nonstandard account defaults while exercising rename/subuid failure handling.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally unusual/nonstandard shell path; useful to verify default-shell propagation and error handling independence.
- `GROUP=10`
  - Sets default primary group when `-n` flow is used (per comments).
- `HOME=/tmp`
  - Overrides default base home directory for created users.
- `INACTIVE=12`
  - Default inactive-days policy after password expiry.
- `EXPIRE=2007-12-02`
  - Hardcoded account expiration date (historical/past date).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Coupled to surrounding test harness layout under `tests/failures/.../config/etc/default/`, which likely mounts/copies this file into an isolated test root.

### Integration role
- Provides controlled defaults so this specific failure test is not affected by host machine policy.
- Helps isolate subuid/rename failure semantics from unrelated runtime environment differences (default shell/group/home/expiry).

### Risks / edge cases
- `EXPIRE=2007-12-02` can force immediate expiration behavior; if test intent is not expiry-related, this may create side effects.
- `SHELL=/bin/foobar` may trigger shell-path validation branches depending on code path, potentially masking the primary failure being tested.
- `HOME=/tmp` can increase collision risk across tests if isolation is weak.
- `GROUP=10` assumes group ID meaning in test root; brittle if fixture setup does not define compatible group mapping.

### Study notes
- For this work item, verify which assertions are specifically about subuid rename failure vs. defaults-induced behavior.
- Check whether test harness sanitizes/group-defines GID `10` and ensures `/bin/foobar` handling is expected, not incidental.
- Confirm fixture load order: this file should be read before `useradd` invocation in the test setup.

