# Research: sources/base-system/shadow/tests/newusers/54_locked_shadow/data/newusers.list

Source group: `group-006806-361c532c8bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/data/newusers.list`

- **Purpose**: Input fixture for `newusers` in a negative-path test (`54_locked_shadow`) where `/etc/shadow` is pre-locked; the user entry is intentionally valid so failure is attributable to locking, not parsing.
- **Important symbols/configuration**: One colon-delimited record: `foo:fooPass:::User Foo - Gecos Field::/bin/sh` (login `foo`, password text provided, UID/GID auto, GECOS set, home empty, shell `/bin/sh`).
- **Dependencies**: Consumed by `newusers` invocation in `newusers.test`; behavior also depends on test setup creating `/etc/shadow.lock`.
- **Integration role**: Acts as the attempted mutation payload while the harness later verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, and `/etc/gshadow` remain unchanged.
- **Risks**: If the record becomes invalid, test could fail for wrong reason (input validation instead of lock handling). Any parser-format change in `newusers` input fields can also invalidate intent.
- **Study notes**: Compare with other lock tests (`53_locked_passwd`, `55_locked_group`, `56_locked_gshadow`) to separate “input semantics” from “locking semantics.”

## FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/data/usage.out`

- **Purpose**: Golden stderr fixture for expected lock-failure diagnostics.
- **Important symbols/configuration**: Exact two-line message text:
  - existing lock file `/etc/shadow.lock` without PID
  - cannot lock `/etc/shadow`; try again later.
- **Dependencies**: `newusers.test` redirects stderr to `tmp/usage.out` and performs exact `diff -au` against this file.
- **Integration role**: Verifies user-facing error reporting for stale/ambiguous shadow lock state, alongside exit status check (`1`) and no-file-mutation checks.
- **Risks**: Highly brittle to wording/punctuation/newline changes, localization, or distro-specific patches; even equivalent behavior can fail test if text differs.
- **Study notes**: This fixture validates UX/diagnostic contract, not just failure outcome; treat message changes as potentially intentional API-level changes for test suite consumers.

