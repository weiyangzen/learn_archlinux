# Research: sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/config/etc/default/useradd

Source group: `group-007248-679f4c78eeac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` defaults file under a subids test case (`68_invalid_subuid_file2`).
- Provides explicit non-default values so tests can verify behavior when `useradd` reads site defaults during account creation flows.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/default-breaking shell path.
- `GROUP=10`: default group ID when `-n` behavior uses configured group logic.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (past date, deterministic for tests).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, testing implicit defaults/absence handling.

**Dependencies**
- Consumed by `useradd(8)` config parsing logic in Shadow.
- Behavior depends on test harness mounting/pointing `/etc/default/useradd` to this fixture path.
- Interacts with account-creation and policy code paths, though this file itself does not define subuid/subgid data.

**Integration role**
- Acts as environment input for a negative/edge test suite focused on subid handling.
- Helps ensure unrelated defaults parsing does not mask or alter expected failure behavior from invalid subuid state.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail shell validation in stricter builds or policies.
- `EXPIRE=2007-12-02` guarantees expired-account semantics; could influence assertions if test expects only subid-related failure.
- `HOME=/tmp` and `GROUP=10` can cause environment-sensitive differences if tests accidentally touch real host state.

**Study notes**
- When reading failures in this test, separate:
  1. subid parse/validation errors, and  
  2. side effects from `useradd` defaults in this fixture.
- Confirm whether test asserts on exact error codes/messages; multiple invalid inputs may change which failure triggers first.

