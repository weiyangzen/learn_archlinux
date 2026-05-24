# Research: sources/base-system/shadow/tests/grouptools/gpasswd/37_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd

Source group: `group-005884-265e861c2d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/37_gpasswd_remove_user_from_group-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a `gpasswd` test scenario (`remove_user_from_group-no_shadow_group`).
- Provides deterministic account-creation defaults so test behavior does not depend on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; helps detect whether defaults are being read/applied.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is relevant.
- `HOME=/tmp`: predictable home base for test-created users.
- `INACTIVE=12`: inactivity lockout interval after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (deliberately old/stable for reproducibility checks).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` logic in shadow tools.
- Indirectly affects `gpasswd` test setup when users/groups are created before group membership operations.
- Depends on test harness mounting/using this file as the effective `/etc/default/useradd` in the scenario.

**Integration role**
- Part of scenario-specific config tree under a single test case.
- Supports controlled preconditions for group-management tests, especially where `/etc/gshadow`/shadow-group behavior is under test.

**Risks / gotchas**
- `SHELL=/bin/foobar` and old `EXPIRE` can cause user creation/login side effects if reused outside isolated tests.
- `GROUP=10` may not map consistently across distros if environment leakage occurs.
- If harness fails to isolate config root, results can become host-dependent.

**Study notes**
- For this test family, verify which commands actually invoke `useradd`; this file only matters if account creation occurs in setup.
- Check neighboring fixture files in the same test case (passwd/group/gshadow variants) to understand full precondition matrix.
- When debugging failures, confirm the effective config path seen by `useradd` in the test namespace/chroot.

