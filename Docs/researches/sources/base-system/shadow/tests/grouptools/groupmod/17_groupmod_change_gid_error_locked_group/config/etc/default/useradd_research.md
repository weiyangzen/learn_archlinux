# Research: sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/default/useradd

Source group: `group-006226-4b89782c45e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/17_groupmod_change_gid_error_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` suite: provides a controlled `etc/default/useradd` config inside the `groupmod` test scenario (`change_gid_error_locked_group`).
- Ensures account-creation defaults are deterministic if test flow invokes `useradd` (directly or indirectly).

**Important symbols/configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful for detecting whether config is being read/applied.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is relevant.
- `HOME=/tmp`: nonstandard home base path to avoid host-like defaults.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: explicit absolute expiry date (very old), good for deterministic expiry semantics.
- Commented options show supported knobs (`SKEL`, `CREATE_MAIL_SPOOL`) but keep them inactive.

**Dependencies**
- Parsed by `useradd(8)` from `/etc/default/useradd`.
- Semantically aligned with shadow account tooling and group/user creation behavior.
- Depends on test harness mounting/copying this file into the test rootfs/config tree.

**Integration role**
- Part of per-test `config/etc/...` overlay, helping isolate tool behavior from host system defaults.
- Supports reproducibility in a `groupmod`-focused test by stabilizing adjacent user-management defaults.

**Risks / caveats**
- `EXPIRE=2007-12-02` can force immediate-expired accounts; safe for tests but risky if reused outside fixtures.
- `SHELL=/bin/foobar` may break login/shell assumptions if this config leaks into broader integration tests.
- `HOME=/tmp` may cause cross-test contamination if home dirs/files are actually created.

**Study notes**
- This file is primarily about environment control, not business logic.
- Nonstandard values are likely deliberate “sentinel” settings to reveal unintended dependency on host defaults.
- When tracing test failures, verify whether `useradd` is invoked and whether this fixture is actually loaded in that test namespace.

