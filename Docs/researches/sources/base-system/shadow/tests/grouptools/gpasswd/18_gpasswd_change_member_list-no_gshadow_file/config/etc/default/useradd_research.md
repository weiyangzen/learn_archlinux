# Research: sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005816-d99aed2c0991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a `shadow` test scenario (`gpasswd` case without `gshadow`).
- Provides deterministic `useradd(8)` defaults so account-creation behavior in tests is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value; useful to verify config reading and avoid silently relying on host defaults.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented optional knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by `useradd` from the `shadow` toolset.
- Semantics tied to command-line flags (`-n`, `-g`) and account-creation logic in `useradd`.
- Test comments reference Debian-style conventions (`adduser`, `users` group mapping), but this file itself is generic config data.

**Integration role**
- Lives under a test-specific `config/etc/default/` tree, so it is likely injected into an isolated test environment rather than system-wide config.
- Supports broader grouptools/gpasswd test setup by stabilizing user account defaults when users are created as part of test preparation.

**Risks / gotchas**
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date); using this outside test isolation could break account provisioning.
- `GROUP=10` and `HOME=/tmp` may not match real distro policies, so portability assumptions must stay within test scope.
- Comment/docs mention behavior that depends on invocation flags; tests must ensure those flags match expectations.

**Study notes**
- If tracing failures, confirm whether `useradd` in this test actually consumes this file (path override/chroot/test root setup).
- Compare with neighboring test fixtures to see which defaults are varied per scenario versus globally fixed.
- Pay attention to interactions between `EXPIRE`/`INACTIVE` and any account state assertions in the related `gpasswd` test.

