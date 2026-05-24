# Research: sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/data/gpasswd.err

Source group: `group-005909-a09c88808863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/data/gpasswd.err`

### Purpose
Test fixture capturing the expected stderr output when `gpasswd -r` runs while `/etc/group` is already locked by a stale lock file (`/etc/group.lock` exists but has no PID).

### Important Symbols / Configuration
- Error lines:
  - `existing lock file /etc/group.lock without a PID`
  - `cannot lock /etc/group; try again later.`
- Implies lock-file semantics in `gpasswd`:
  - lock file path: `/etc/group.lock`
  - target database file: `/etc/group`
  - stale/invalid lock detection path (missing PID metadata)

### Dependencies
- Used by the shadow test harness for `gpasswd` group-tool tests.
- Depends on exact stderr string matching by the test framework (likely diff/compare against fixture).

### Integration Role
- Acts as a golden output file for negative-path behavior in test case `43_gpasswd_-r_locked_group`.
- Verifies user-facing diagnostics and lock-failure handling remain stable across code changes.

### Risks
- Brittle to wording changes, punctuation, or path formatting in `gpasswd` diagnostics.
- Locale/i18n changes could break comparisons if tests assume English output.
- Environment differences (lock path conventions) could invalidate fixture expectations.

### Study Notes
- This fixture documents expected behavior for stale lock-file detection, not successful lock recovery.
- When modifying locking or error messaging in `gpasswd`, this file likely needs synchronized updates with test logic.
- Good anchor for tracing lock handling code paths around `/etc/group` access and stale lock validation.

