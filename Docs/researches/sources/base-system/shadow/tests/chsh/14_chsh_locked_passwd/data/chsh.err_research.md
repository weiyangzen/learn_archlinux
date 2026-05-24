# Research: sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/data/chsh.err

Source group: `group-004823-2bd5cf4c83a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/data/chsh.err`

### Purpose
Expected `stderr` fixture for a `chsh` test case where `/etc/passwd` is already locked by a stale lockfile (lock file exists but has no PID). It defines the exact user-facing error output the test should match.

### Important symbols/configuration
- Error line 1: `existing lock file /etc/passwd.lock without a PID`
- Error line 2: `cannot lock /etc/passwd; try again later.`
- Hardcoded paths in output:
  - `/etc/passwd.lock`
  - `/etc/passwd`

### Dependencies
- Consumed by the Shadow test harness for `tests/chsh/14_chsh_locked_passwd`.
- Coupled to `chsh` error-string formatting and wording.
- Likely compared as exact text (including punctuation/newlines).

### Integration role
Acts as a regression oracle: verifies `chsh` handles stale lock detection and reports a safe failure instead of proceeding with passwd modifications.

### Risks
- Brittle against upstream message wording changes, localization, or punctuation edits.
- Path or lock-handling behavior changes can fail test even if functional behavior remains acceptable.
- If tests run under non-C locale and harness does not force locale, output mismatch risk increases.

### Study notes
- Confirm whether harness does exact match vs pattern match.
- Check companion expected exit status file (if present) to capture full behavior contract.
- Verify locale normalization (`LC_ALL=C`) in this test family to keep fixture stable.

