# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/config/etc/default/useradd

Source group: `group-005681-2ad23c0cfc8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/config/etc/default/useradd`

- **Purpose:** Test fixture for `shadow` test suite (`chgpasswd` usage case about `-e`/`-c` exclusivity). It provides a controlled `/etc/default/useradd` so account defaults are deterministic during test execution.
- **Important symbols/config:**
  - `SHELL=/bin/foobar`: intentionally nonstandard default shell value to verify config parsing/propagation behavior.
  - `GROUP=10`: default primary group when relevant options are used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: default inactivity lockout days after password expiry.
  - `EXPIRE=2007-12-02`: explicit default account expiration date.
  - `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference knobs (not active in this fixture).
- **Dependencies:** Consumed by shadow user-management tools that read `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant when tests invoke tools that depend on account defaults).
- **Integration role:** Acts as a test-local config override under `tests/.../config/etc/default/useradd`, isolating behavior from host system defaults and making CLI-usage tests reproducible.
- **Risks/edge cases:**
  - Hardcoded date (`2007-12-02`) is intentionally stale; can trigger expiration-related behavior unexpectedly if test assumptions drift.
  - Fake shell path (`/bin/foobar`) can break tests that require executable login shell unless test is purely config/usage validation.
  - Group ID `10` and `HOME=/tmp` may collide with host/container expectations if isolation is incomplete.
- **Study notes:** When analyzing failures in this test family, first check whether the test harness actually mounts/uses this fixture file; many false negatives come from reading host `/etc/default/useradd` instead of this scoped config.

