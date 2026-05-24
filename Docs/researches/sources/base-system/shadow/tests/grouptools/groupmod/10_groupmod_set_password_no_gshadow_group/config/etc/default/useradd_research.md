# Research: sources/base-system/shadow/tests/grouptools/groupmod/10_groupmod_set_password_no_gshadow_group/config/etc/default/useradd

Source group: `group-006199-47835935e8a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/10_groupmod_set_password_no_gshadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` suite: provides a non-default `/etc/default/useradd` to control account-creation defaults during `groupmod`-related testing.
- Located under `10_groupmod_set_password_no_gshadow_group`, so it likely supports a scenario where group password handling is exercised without a matching `gshadow` group entry.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path, useful to detect whether defaults are read/applied.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: account disable delay (days) after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/past date).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional behaviors but are inactive.

**Dependencies**
- Consumed by `useradd(8)` behavior in shadow tools/tests.
- Semantics depend on shadow’s config parser for `/etc/default/useradd`.
- Test likely also depends on surrounding fixture tree (groupmod test harness, passwd/group/gshadow state).

**Integration role**
- Acts as deterministic input to ensure test reproducibility.
- Helps verify that group/password operations are robust even when user defaults are atypical or potentially invalid (`/bin/foobar`, old `EXPIRE`).

**Risks / edge cases**
- `EXPIRE` in the past could immediately expire created accounts; tests must account for that side effect.
- Nonexistent shell path may fail in stricter environments if account validation is enforced.
- `GROUP=10` assumes fixture/system mapping is controlled; mismatch could cause brittle behavior outside isolated test environments.

**Study notes**
- Correlate with the test script/assertions in the same case directory to confirm which fields are actually exercised.
- Check whether this file is bind-mounted/copied into a chroot/test rootfs, since host `/etc/default/useradd` differences would otherwise affect outcomes.
- Verify parser expectations for date format and whether invalid/missing keys fall back to compiled defaults.

