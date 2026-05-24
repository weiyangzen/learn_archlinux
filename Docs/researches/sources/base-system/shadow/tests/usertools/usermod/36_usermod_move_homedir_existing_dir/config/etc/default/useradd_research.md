# Research: sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/config/etc/default/useradd

Source group: `group-008156-fb757feaeda0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `shadow` user-management tests, specifically the `usermod` scenario `36_usermod_move_homedir_existing_dir`.
  - Provides a deterministic `etc/default/useradd` so test behavior does not depend on host defaults.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell to verify config parsing/propagation paths.
  - `GROUP=10`: default primary group when `-n` semantics are involved.
  - `HOME=/tmp`: default base home directory for account creation.
  - `INACTIVE=12`: account disable window after password expiry.
  - `EXPIRE=2007-12-02`: default account expiration date (fixed historical value for reproducibility).
  - Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but are intentionally inactive in this fixture.

- **Dependencies**
  - Consumed by `useradd`/`usermod` tooling in the test harness (not production system config).
  - Depends on parser behavior of shadow utilities for `/etc/default/useradd` key-value format.

- **Integration role**
  - Part of per-test isolated config tree under `tests/usertools/usermod/.../config`.
  - Supports validating home-directory move behavior when target/default account properties are non-default and explicit.

- **Risks / edge cases**
  - `SHELL=/bin/foobar` may fail if a test unexpectedly validates shell existence rather than just config handling.
  - `EXPIRE` fixed in the past can trigger account-expired paths if test setup accidentally creates users from this default.
  - If fixture leaks into broader test scope, it can cause unrelated test failures due to unusual defaults (`HOME=/tmp`, `GROUP=10`).

- **Study notes**
  - Treat this as **test input data**, not recommended system defaults.
  - When debugging this test, check whether code path reads defaults from this fixture vs runtime system files.
  - Useful probe points: default resolution order, handling of existing home dirs, and whether `usermod` honors or ignores `useradd` defaults in move-home flows.

