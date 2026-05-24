# Research: sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005784-f62d6b8258cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `gpasswd` test scenario `10_gpasswd_change_member_list-no_shadow_group`.
- Provides deterministic `useradd(8)` defaults so account/group setup in the test environment is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to verify config parsing/propagation, not real login usability.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate optional defaults intentionally left inactive.

**Dependencies**
- Consumed by `useradd` behavior in the test environment.
- Depends on shadow-utils config parsing conventions for `/etc/default/useradd`.
- Indirectly affects `gpasswd` test setup via whichever users/groups are created before membership edits.

**Integration role**
- Part of per-test config sandbox under `.../config/etc/default/...`; likely overlaid into an isolated rootfs/chroot for this case.
- Ensures account creation defaults are controlled while testing group membership changes in environments without shadow group support.

**Risks / edge cases**
- `EXPIRE` is in the past (relative to modern runs), which can create immediately expired accounts and unexpected auth/account-state behavior if tests rely on active users.
- Fake shell path (`/bin/foobar`) can break login/su-related operations if invoked rather than just recorded.
- `GROUP=10` assumes GID availability/meaning in the test namespace; collisions can alter expected ownership/group semantics.

**Study notes**
- Confirm in this test case whether `useradd` is called directly and with which flags (`-n`, `-g`, etc.); that determines whether `GROUP` is exercised.
- Check whether the harness validates only `/etc/group` membership edits or also account validity, since `INACTIVE`/`EXPIRE` may introduce side effects.
- Cross-check sibling test configs to see whether these “odd” defaults are deliberate stress inputs versus inherited boilerplate.

