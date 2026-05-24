# Research: sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005804-9b0faf3add01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/15_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a `gpasswd` test scenario (`no_gshadow_file`).
- Provides deterministic non-system defaults so account/group setup behavior is predictable during test execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell value; useful to verify config consumption without relying on host defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults from binary/build/runtime behavior apply.

**Dependencies**
- Parsed by `useradd(8)` from shadow tools.
- Interacts with test harness filesystem layout under `config/etc/default/...`.
- Indirect dependency on user/group creation steps that may precede `gpasswd` assertions.

**Integration role**
- Supports the `gpasswd` test by controlling user defaults in the sandboxed test environment, especially where missing `gshadow` changes code paths.
- Helps isolate test behavior from host `/etc/default/useradd`.

**Risks / edge cases**
- `EXPIRE` set to a historical date can create immediately expired accounts, which may affect downstream steps if tests assume active users.
- Fake shell (`/bin/foobar`) may break login/shell-invoking paths if any step executes user shells.
- `GROUP=10` assumes group ID semantics in the test image; mismatch could alter expectations.

**Study notes**
- For this test family, verify whether account creation is only preparatory metadata or functionally required by `gpasswd`.
- Cross-check companion fixtures (`passwd`, `group`, `gshadow` presence/absence) to confirm which defaults are actually exercised vs. inert.

