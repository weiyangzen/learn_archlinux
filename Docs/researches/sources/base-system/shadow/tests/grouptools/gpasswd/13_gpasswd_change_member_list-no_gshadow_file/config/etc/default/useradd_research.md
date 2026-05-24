# Research: sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005796-7b54734e7c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `gpasswd` scenario `13_gpasswd_change_member_list-no_gshadow_file`.
- Provides a deterministic `/etc/default/useradd` so account-creation defaults are controlled during the test run.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: overrides default login shell for `useradd`.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate optional behavior not enabled in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Consumed by `useradd(8)` logic from Shadow tools.
- Indirectly affects tests that create users/groups before invoking `gpasswd`.
- Relies on test environment honoring this fixture path as `/etc/default/useradd`.

**Integration role in this test area**
- Lives under a `gpasswd` test case focused on member-list changes without `gshadow`.
- Ensures user/group setup side effects are predictable, reducing host-environment variance.

**Risks / edge considerations**
- `SHELL=/bin/foobar` is likely non-existent; useful for robustness testing but could break flows that validate executable shells.
- `EXPIRE` is in the past relative to modern runtimes, which may intentionally force expired-account behavior and can confound unrelated assertions.
- `GROUP=10` assumes a specific GID meaning; portability risk across distros/test containers.
- `HOME=/tmp` may cause collisions or cleanup issues if multiple tests run concurrently.

**Study notes**
- Distinguish which test assertions depend on `gpasswd` behavior vs. user defaults set here.
- Check whether this fixture is copied verbatim into a chroot/test rootfs or merged with other defaults.
- Compare with neighboring test fixtures to see which defaults are intentionally varied per case.

