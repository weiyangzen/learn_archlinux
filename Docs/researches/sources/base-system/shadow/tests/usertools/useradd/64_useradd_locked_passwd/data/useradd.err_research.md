# Research: sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/data/useradd.err

Source group: `group-007952-3fda7aa27f1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/data/useradd.err`

### Purpose
Defines the expected `stderr` output for a `useradd` test case where `/etc/passwd.lock` already exists but is malformed (no PID), and `useradd` refuses to proceed.

### Important Symbols / Configuration
- Error line 1: `existing lock file /etc/passwd.lock without a PID`
- Error line 2: `cannot lock /etc/passwd; try again later.`
- Paths encoded in fixture:
  - `/etc/passwd.lock`
  - `/etc/passwd`
- Behavior implied: lock-file sanity check + fail-closed locking path.

### Dependencies
- Consumed by the shadow test harness for `usertools/useradd/64_useradd_locked_passwd`.
- Depends on exact string matching (or line matching) against `useradd` stderr output.

### Integration Role
This fixture is a regression guard for lock-handling behavior in `useradd`, ensuring:
- stale/invalid lockfiles are detected,
- account database updates are blocked when lock state is unsafe.

### Risks
- Brittle to wording/path changes in upstream `useradd` diagnostics.
- Locale/i18n differences can break strict-output tests if not forced to C locale.
- Any change in lock error sequencing could invalidate expected output even if behavior remains safe.

### Study Notes
- Treat this as an error-contract artifact, not implementation logic.
- If this test fails, inspect:
  1. lockfile validation logic changes,
  2. stderr phrasing changes,
  3. test locale/environment affecting message text.

