# Research: sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/default/useradd

Source group: `group-007168-4a7bb90f22a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/48_usermod_-v_invalid_range3/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` subids scenario (`-v invalid range3`), providing a controlled `/etc/default/useradd` baseline.
- Deliberately sets nonstandard defaults to exercise parsing/validation behavior and side effects during account-related test operations.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual login shell value.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory override.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiry date (past date).
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` left unset to rely on defaults.

**Dependencies**
- Consumed by Shadow user-management tooling (`useradd` defaults reader), indirectly relevant when tests invoke `usermod`/`useradd` flows.
- Depends on test harness mounting/pointing config lookup to this fixture path instead of host system defaults.

**Integration role**
- Isolates test behavior from real system `/etc/default/useradd`.
- Ensures reproducible environment for subid-related negative-case tests by pinning account defaults, including edge-ish values.

**Risks**
- If fixture is accidentally used outside test sandbox, invalid shell and expired default date could create broken/disabled accounts.
- Semantics may drift if parser behavior changes (date format handling, group/shell validation), causing brittle tests.
- Hidden coupling: tests may pass/fail based on these defaults rather than only the targeted `-v` range validation.

**Study notes**
- Verify which test assertions actually depend on each key versus incidental inheritance.
- Cross-check whether `EXPIRE` and `INACTIVE` are expected to be ignored in this specific subids test.
- Confirm harness guarantees config isolation to prevent host contamination.

