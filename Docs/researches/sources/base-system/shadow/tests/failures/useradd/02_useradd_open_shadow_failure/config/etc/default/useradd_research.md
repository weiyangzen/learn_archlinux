# Research: sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/default/useradd

Source group: `group-005468-752c9f62a2a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a **failure-path** test case (`useradd_open_shadow_failure`).  
It provides deterministic baseline defaults so the test can isolate failure behavior (opening `shadow`) from unrelated system defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally nonstandard shell path; useful to ensure shell validity is not the primary success factor in this failure test.
- `GROUP=10`
  - Sets default group when `-n` is used; otherwise user private group behavior still applies per comments.
- `HOME=/tmp`
  - Default parent home directory for account creation.
- `INACTIVE=12`
  - Password inactivity grace period (days) after expiry.
- `EXPIRE=2007-12-02`
  - Default account expiration date (historical fixed value).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

### Dependencies
- Consumed by `useradd(8)` as `/etc/default/useradd`-style config.
- Behavior also depends on invocation flags (`-n`, `-g`) and runtime access to account DB files (`/etc/passwd`, `/etc/shadow`, etc.).
- Test harness likely mounts/injects this file under an isolated root/config tree.

### Integration role
- Part of a targeted negative test suite under `shadow/tests/failures`.
- Works as controlled input to keep default-related behavior stable while validating that `useradd` handles shadow-open failure correctly.

### Risks / edge considerations
- `EXPIRE=2007-12-02` is always in the past relative to modern runs; could trigger additional expiration-related effects if test assertions are broad.
- `SHELL=/bin/foobar` may cause extra warnings/errors in environments that validate shell existence.
- `HOME=/tmp` may interact with permissions/cleanup policy in CI containers.
- If fixture is reused outside this test, these atypical defaults can create misleading failures.

### Study notes
- Verify test assertions focus specifically on shadow-open failure, not downstream account validity.
- Check whether harness stubs filesystem/account files to avoid environmental leakage from host defaults.
- Compare with sibling failure fixtures to see which defaults are intentionally varied vs. constant across tests.

