# Research: sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/config/etc/default/useradd

Source group: `group-005480-dc181de1a341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/config/etc/default/useradd`

- **Purpose:** Test fixture for `useradd` defaults in a failure-case test (`05_useradd_rename_passwd_failure`). It provides deterministic non-system defaults so the test runs against known inputs rather than host `/etc/default/useradd`.
- **Important symbols/configuration:**
  - `SHELL=/bin/foobar` (intentionally nonstandard path; useful for exercising handling of configured shell defaults).
  - `GROUP=10` (numeric default group when `-n` behavior applies, per comments).
  - `HOME=/tmp` (default home base).
  - `INACTIVE=12` (post-expiry disable interval).
  - `EXPIRE=2007-12-02` (fixed account expiry date).
  - `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so they should not affect runtime unless test harness modifies them.
- **Dependencies:** Consumed by `useradd(8)` logic from shadow’s config parsing path for `/etc/default/useradd`; behavior depends on how the test harness mounts/copies this file into an isolated test root.
- **Integration role:** Acts as part of the per-test config tree (`config/etc/default/...`) used to shape `useradd` behavior while the test targets passwd-rename failure handling.
- **Risks / fragility:**
  - Fixed historical `EXPIRE` date may induce immediate-expiry semantics and can couple outcomes to date-handling code paths.
  - Nonexistent shell path may trigger validation/fallback paths that can mask the primary failure under test if assertions are not tightly scoped.
  - Numeric group (`10`) is environment-sensitive unless the test controls `/etc/group`.
- **Study notes:** Verify in surrounding test assets which fields are actually asserted. In particular, check whether this case is validating passwd-rename error handling only, or also default-field propagation/validation from `/etc/default/useradd`.

