# Research: sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/config/etc/default/useradd

Source group: `group-005975-9acc6148093a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration used within a `gpasswd` test scenario (`60_gpasswd_add_long_user_to_group`).
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for verifying tools do not require a valid interactive shell during this test flow.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: forces home creation/default path into a predictable writable location.
- `INACTIVE=12`: inactivity lockout policy after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical date, intentionally deterministic).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate optional behaviors deliberately left disabled/unset for this case.

**Dependencies**
- Consumed by `useradd(8)` logic (from shadow tools) when accounts are created in the test environment.
- Indirectly affects `gpasswd` test outcomes by shaping user/group/account state before group membership operations.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, suggesting isolation from host defaults.
- Supports the group-tools test harness by pinning account defaults across runs and environments.

**Risks / edge cases**
- Invalid shell (`/bin/foobar`) and expired date (`2007-12-02`) can break assumptions if a test unexpectedly performs login/expiry validation.
- `HOME=/tmp` may create cross-test interference if cleanup is incomplete.
- Hard-coded `GROUP=10` may be environment-sensitive unless fully namespaced by the harness.

**Study notes**
- Verify where this file is bind-mounted/copied into the test root and when `useradd` is invoked.
- Check whether the target test asserts behavior despite expired accounts or simply ignores account-aging fields.
- Compare with neighboring test fixtures to distinguish intentional stress values vs inherited defaults.

