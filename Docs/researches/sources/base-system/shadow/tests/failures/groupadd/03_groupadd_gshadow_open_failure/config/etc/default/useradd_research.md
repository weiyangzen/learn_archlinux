# Research: sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005266-09ebdd4d5ef2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used inside a Shadow test scenario (`groupadd` failure suite).
- Provides deterministic `useradd` defaults in the test config tree rather than relying on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` (documented but inactive).

**Dependencies**
- Parsed by Shadow `useradd` logic (or shared default-config parsing utilities) when operations consult `/etc/default/useradd`.
- Depends on test harness mounting this file at the expected path in the test root/config layout.

**Integration role in this failure test**
- Acts as environment shaping for account-management defaults during the `groupadd_gshadow_open_failure` case.
- From this file alone, it is not provable whether `groupadd` directly reads these keys; it may be part of a broader shared config fixture for consistency across tests.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) and expired default date (`2007-12-02`) can trigger failures in tests that accidentally invoke `useradd` behavior.
- `HOME=/tmp` can create side effects if filesystem isolation is weak.
- If parser behavior changes (date format, missing keys, comment handling), this fixture may stop reflecting intended legacy/default semantics.

**Study notes**
- Verify where `/etc/default/useradd` is loaded in Shadow code paths and whether `groupadd` touches it directly or only indirectly.
- Check neighboring fixtures in the same test tree for pattern consistency (same defaults reused vs test-specific overrides).
- Confirm whether the failure assertion is strictly about `gshadow` open errors, to ensure this config is not a hidden confounder.

