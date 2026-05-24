# Research: sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/default/useradd

Source group: `group-007244-b740ade53569`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test case `67_invalid_subuid_file1`.
- Provides a controlled `/etc/default/useradd` with intentionally unusual/strict values to drive deterministic behavior when accounts are created during tests.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: Nonstandard shell path; likely used to verify handling of configured default shell values.
- `GROUP=10`: Sets default primary group only when `useradd -n` is used (per comments).
- `HOME=/tmp`: Overrides default home base for new users.
- `INACTIVE=12`: Days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: Fixed default account expiry date (historical/past date).
- Commented optional knobs:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Consumed by `useradd(8)` behavior in tests.
- Semantics depend on shadow’s parser for `/etc/default/useradd` and command-line flag interactions (`-n`, `-g`).

**Integration role**
- Acts as part of test environment config under `tests/subids/.../config/etc/default/`.
- Supports subid-related test setup indirectly by controlling account defaults used during test user creation.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if test unexpectedly requires executable shell validation at creation/login time.
- `EXPIRE=2007-12-02` can cause immediate expiry-dependent behavior; may mask unrelated failures if not expected.
- `HOME=/tmp` can collide with shared temp usage in parallel tests if isolation is weak.
- `GROUP=10` assumes stable group mapping in fixture environment.

**Study notes**
- Comments document intended `useradd` semantics and are part of what should be validated in tests.
- Distinguish behavior when defaults are read vs overridden by CLI options.
- In this fixture, commented keys are useful as reference but inactive for runtime behavior.

