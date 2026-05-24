# Research: sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/default/useradd

Source group: `group-005900-b60bf8273b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within a `gpasswd` test scenario (`remove_user_from_group` when no `gshadow` file exists).
- Provides deterministic account-creation defaults so test behavior is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to confirm test isolation from host defaults.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: forces home dir default away from `/home`.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/static test value).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate explicitly unused defaults in this fixture.

**Dependencies**
- Consumed by Shadow tools reading `/etc/default/useradd` (primarily `useradd`; indirectly impacts test-created users/groups).
- Depends on test harness mounting this file at the expected path in the test environment.

**Integration role**
- Supports the `gpasswd` test by shaping user/group state setup before group membership removal is exercised.
- In a “no `gshadow`” test, stable `useradd` defaults help ensure failures/successes are attributable to `gpasswd`/group-file logic, not environment drift.

**Risks / edge cases**
- `EXPIRE` is in the past; if tests accidentally evaluate real-time account validity, this can cause confusing side effects.
- `SHELL=/bin/foobar` may break flows that assume executable login shells if reused outside tightly scoped tests.
- `GROUP=10` assumes predictable group mapping in test image; brittle if environment differs.

**Study notes**
- Verify whether this fixture is only for setup or also asserted in test expectations.
- Cross-check related test files for creation of users via `useradd` options (`-n`, `-g`) to understand which defaults actually matter here.
- Confirm test harness isolates `/etc/default/useradd` from host system to avoid contamination.

