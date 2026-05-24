# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/default/useradd

Source group: `group-005689-d52c10466058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/config/etc/default/useradd)

- **Purpose**
  - Test fixture for `etc/default/useradd` values inside a `shadow` test scenario (`chgpasswd/...usage-s_invalid`), providing deterministic defaults for account creation behavior in the test environment.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path.
  - `GROUP=10`: fixed default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default home base directory.
  - `INACTIVE=12`: disables account 12 days after password expiry.
  - `EXPIRE=2007-12-02`: fixed absolute account expiry date.
  - Commented options indicate optional behavior not enabled here: `SKEL`, `CREATE_MAIL_SPOOL`.

- **Dependencies**
  - Consumed by shadow account-management tooling that reads `/etc/default/useradd` (primarily `useradd` behavior, not necessarily `chgpasswd` directly).
  - Relies on test harness placing this file in the effective `/etc/default/useradd` inside the test root/config overlay.

- **Integration role**
  - Establishes controlled defaults that can affect any user setup steps executed before/around `chgpasswd` tests.
  - Helps avoid host-environment leakage by pinning values in the test config tree.

- **Risks / sharp edges**
  - `SHELL=/bin/foobar` can create unusable login shells if account login is exercised.
  - `EXPIRE=2007-12-02` is always in the past, which can force immediate expiration-related behavior.
  - `HOME=/tmp` and fixed `GROUP=10` are environment-specific and may hide portability issues if test assumptions change.
  - If reused outside isolated tests, these defaults are unsafe/unrealistic.

- **Study notes**
  - Verify whether this specific `chgpasswd` test path actually invokes `useradd`; if not, this file may be inert fixture baggage.
  - Cross-check sibling test cases for differing `useradd` defaults to understand which behaviors are intentionally varied per case.
  - Trace harness setup scripts to confirm when this config is copied/chroot-mounted and which binaries read it.

