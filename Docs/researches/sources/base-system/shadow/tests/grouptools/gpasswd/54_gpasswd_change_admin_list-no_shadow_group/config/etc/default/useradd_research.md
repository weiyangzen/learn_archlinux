# Research: sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005952-72eb757f52d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` defaults inside a Shadow test scenario (`gpasswd` test tree).
  - Provides deterministic non-system defaults so test behavior is isolated from host `/etc/default/useradd`.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to detect whether defaults are being read/applied.
  - `GROUP=10`: default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: disable account 12 days after password expiry.
  - `EXPIRE=2007-12-02`: default absolute account expiry date (historical/past date).
  - Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional behavior not active in this fixture.

- **Dependencies**
  - Parsed by Shadow `useradd(8)` logic (typically through libmisc/defaults parsing).
  - Semantic coupling to command-line behavior of `useradd` flags (`-n`, `-g`, etc.).

- **Integration role**
  - Lives under a `gpasswd` test case config tree, so likely part of an isolated fake `/etc` used by the test harness.
  - Helps ensure tests do not accidentally depend on machine-local defaults.

- **Risks / edge cases**
  - `EXPIRE=2007-12-02` may force immediate expiry if consumed directly, which can affect account-creation flows.
  - `SHELL=/bin/foobar` may fail downstream if tests expect executable login shells.
  - If harness path redirection fails, host config could leak in and invalidate test assumptions.

- **Study notes**
  - Verify where this fixture is mounted/injected (env vars, chroot, test helper).
  - Check whether this specific `gpasswd` test actually invokes `useradd`; if not, this file may be shared scaffolding.
  - Confirm parser expectations for date format and handling of commented defaults.

