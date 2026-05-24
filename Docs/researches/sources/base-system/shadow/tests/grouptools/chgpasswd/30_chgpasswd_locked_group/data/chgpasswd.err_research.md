# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/data/chgpasswd.err

Source group: `group-005737-302ccc1de980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/data/chgpasswd.err`

### Purpose
Expected stderr fixture for a `chgpasswd` test case where `/etc/group` is already locked via a stale lock file (`/etc/group.lock` without PID). It validates error messaging and lock-failure behavior.

### Important symbols / configuration
- Error line 1: `existing lock file /etc/group.lock without a PID`
- Error line 2: `cannot lock /etc/group; try again later.`
- Implied test condition: lock file exists but does not contain a valid owning process ID.

### Dependencies
- Consumed by the test harness for `shadow` grouptools `chgpasswd` tests.
- Depends on exact stderr string matching (likely line-by-line or full-file compare).

### Integration role
- Acts as a golden output artifact for regression testing lock handling.
- Confirms `chgpasswd` fails safely and communicates retry guidance instead of proceeding with group file mutation.

### Risks
- Brittle to upstream message wording changes (punctuation/path text can break tests).
- Locale/i18n differences could invalidate exact-match expectations if tests are not forced to `C` locale.
- Path assumptions (`/etc/group`, `/etc/group.lock`) may limit portability in sandboxed or redirected test environments.

### Study notes
- This fixture indicates the test distinguishes stale lock detection (“without a PID”) from generic lock contention.
- Useful anchor when tracing lockfile handling code paths in `chgpasswd` and shared shadow lock utilities.

