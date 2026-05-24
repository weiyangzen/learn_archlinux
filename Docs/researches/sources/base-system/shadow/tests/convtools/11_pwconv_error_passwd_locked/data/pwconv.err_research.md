# Research: sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/data/pwconv.err

Source group: `group-005060-7bf47a8b6805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/11_pwconv_error_passwd_locked/data/pwconv.err`

**Purpose**
- Golden stderr fixture for a `pwconv` failure-path test.
- Captures expected output when `/etc/passwd.lock` exists but does not contain a valid PID, and locking `/etc/passwd` fails.

**Important symbols / configuration**
- Hardcoded lock paths/messages:
  - `/etc/passwd.lock`
  - `/etc/passwd`
- Error text implies two checks:
  1. Lock file exists but PID is missing/invalid.
  2. Final lock acquisition failure with retry advice.

**Dependencies**
- `pwconv` behavior from `shadow` lock-handling code.
- Test harness that compares command stderr to this file (likely exact or near-exact match).

**Integration role**
- Used by `convtools` test case `11_pwconv_error_passwd_locked` to validate correct diagnostics for locked-passwd scenarios.
- Helps ensure regression coverage for stale/invalid lockfile handling.

**Risks**
- Brittle against message wording changes, punctuation differences, or localization.
- Path assumptions (`/etc/...`) may fail in sandboxed/chrooted test environments if remapping is inconsistent.

**Study notes**
- If this test fails, verify:
  - Locale is fixed (usually `C`) for deterministic stderr.
  - Lockfile simulation in test setup matches “without a PID” condition.
  - Upstream `pwconv` message text changes were intentional before updating fixture.

