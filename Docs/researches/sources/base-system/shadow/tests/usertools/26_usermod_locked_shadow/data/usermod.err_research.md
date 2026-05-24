# Research: sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/data/usermod.err

Source group: `group-007413-a92ff1e975df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/data/usermod.err`

### Purpose
This file is a golden stderr fixture for a `usermod` test case that simulates `/etc/shadow` being locked by a stale lock file (present but missing PID metadata). The test likely asserts exact failure messaging and lock-handling behavior.

### Important symbols / configuration
- Error line 1: `existing lock file /etc/shadow.lock without a PID`
- Error line 2: `cannot lock /etc/shadow; try again later.`
- Implied lock path: `/etc/shadow.lock`
- Implied target database: `/etc/shadow`

### Dependencies
- Consumed by the Shadow test harness for `tests/usertools/26_usermod_locked_shadow`.
- Coupled to `usermod` stderr wording and ordering.
- Depends on locale/stderr normalization assumptions (typically C locale for stable text).

### Integration role
- Acts as expected-output data for negative-path validation.
- Confirms `usermod` refuses to proceed when lock state is invalid/stale rather than silently recovering.
- Protects against regressions in concurrency/locking diagnostics.

### Risks
- Brittle against upstream message text changes, punctuation changes, or reordering.
- Locale differences can break comparisons if test environment is not pinned.
- Path hardcoding (`/etc/shadow`) may fail in patched or containerized variants if message format differs.

### Study notes
- Compare with sibling lock-related fixtures to map lock policy across tools (`useradd`, `userdel`, etc.).
- Check whether test also validates exit code, not just stderr text.
- Useful anchor when auditing lockfile PID semantics and stale-lock handling in Shadow utilities.

