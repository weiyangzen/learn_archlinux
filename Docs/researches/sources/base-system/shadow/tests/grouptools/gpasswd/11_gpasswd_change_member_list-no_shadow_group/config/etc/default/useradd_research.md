# Research: sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005788-2008f7df1a42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/11_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a `shadow` test scenario (`gpasswd` / member-list change / no shadow-group).
- Provides deterministic account-creation defaults in the test environment rather than relying on host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (static, old date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented guidance, so not active in this fixture.

**Dependencies**
- Parsed by `useradd` from the shadow suite (`/etc/default/useradd` semantics).
- Indirectly affects any test helper/script that creates users during this case.

**Integration role**
- Acts as environment config under test-local `config/etc/default/useradd`.
- Supports reproducible preconditions for `gpasswd`-related behavior by fixing user defaults during setup.

**Risks / edge cases**
- `EXPIRE=2007-12-02` can create immediately expired accounts if expiration is evaluated strictly.
- `SHELL=/bin/foobar` may fail if shell existence/validity is checked by setup logic.
- `GROUP=10` assumes group ID/name mapping in the test rootfs; mismatch can break setup.
- `HOME=/tmp` can cause shared-path side effects if tests are not isolated.

**Study notes**
- Verify in the paired test script which `useradd` flags are used (`-n`, `-g`, `-M`, etc.) to know which defaults are actually exercised.
- Cross-check neighboring fixture directories to see whether this file is intentionally varied to trigger this specific `gpasswd` test path.

