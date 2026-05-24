# Research: sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/default/useradd

Source group: `group-007192-dff60b5c3d9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` default configuration parsing, used inside a `tests/subids/...` scenario.
- Provides explicit non-default values so tests can verify behavior that depends on `/etc/default/useradd` inputs.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: sets default login shell for newly created users (intentionally unusual value, likely to detect whether config is actually applied).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date, useful for deterministic checks).
- Commented options indicate supported keys but intentionally unused here:
  - `SKEL` (skeleton dir)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Consumed by Shadow utilities/tests that read `/etc/default/useradd` (primarily `useradd`; possibly related account-management flows in test setup/teardown).
- Depends on parser support for key/value lines and comments in canonical Debian-like format.

**Integration Role**
- Lives under `tests/subids/54_userdel_one_subgid_range/...`, so it likely participates in end-to-end setup where users/groups are created before `userdel`/subgid assertions.
- Serves as controlled environment input to avoid host-system defaults affecting test outcomes.

**Risks / Gotchas**
- `EXPIRE` hardcoded to 2007 can create immediately expired accounts; safe in tests but dangerous if reused outside fixture context.
- `SHELL=/bin/foobar` may be nonexistent; good for detection, bad if a test unexpectedly requires valid login shell behavior.
- `GROUP=10` assumes fixture-managed group database alignment; mismatch could cause failures unrelated to target logic.
- `HOME=/tmp` can collide across runs if user cleanup is incomplete.

**Study Notes**
- In this file, comments document semantics; actual active keys are only the uncommented assignments.
- For research follow-up, inspect corresponding test scripts/assertions in `54_userdel_one_subgid_range` to map which fields are intentionally validated vs incidental noise.


