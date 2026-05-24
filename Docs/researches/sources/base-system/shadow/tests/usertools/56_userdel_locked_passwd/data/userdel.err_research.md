# Research: sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/data/userdel.err

Source group: `group-007533-13a9668ffac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/data/userdel.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case (`56_userdel_locked_passwd`) validating `userdel` behavior when `/etc/passwd.lock` already exists but is malformed (no PID).

**Important symbols / configuration**
- Hard-coded diagnostic lines:
  - `existing lock file /etc/passwd.lock without a PID`
  - `cannot lock /etc/passwd; try again later.`
- Encodes expected lock-file path semantics (`/etc/passwd.lock` guarding `/etc/passwd`).

**Dependencies**
- Depends on `userdel` emitting these exact messages on stderr for this failure mode.
- Depends on test harness doing exact/near-exact output comparison against this file.
- Implicitly sensitive to locale/message catalog settings (must run in deterministic locale for stable text).

**Integration role**
- Acts as expected-output data consumed by the usertools test suite.
- Confirms lock-handling error path and user-facing diagnostics, not functional deletion success.

**Risks**
- Brittle to upstream wording/punctuation changes in `userdel`.
- Locale drift can cause false negatives if translated messages appear.
- Path assumptions (`/etc/passwd*`) may not generalize to patched or nonstandard builds.

**Study notes**
- Treat this as contract text for one negative-path regression.
- When failures occur, first check: message text changes, locale settings, and lock-file parsing behavior.

