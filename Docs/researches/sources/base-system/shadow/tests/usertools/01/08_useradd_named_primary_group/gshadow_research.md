# Research: sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group/gshadow

Source group: `group-007284-3c83db75eb7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` — `sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group/group`
- **Purpose:** Baseline `/etc/group` fixture for the `useradd` test case about named primary groups.
- **Important symbols/config:** Standard `name:x:GID:members` format; includes system groups plus `users` (GID 100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102). No explicit group for `test1`.
- **Dependencies:** Must stay UID/GID-consistent with companion `passwd`, `shadow`, and `gshadow` fixtures.
- **Integration role:** `useradd` test logic likely mutates or checks this file to verify primary-group behavior when group is specified by name.
- **Risks:** Any accidental GID drift or missing group entry can make test outcomes ambiguous (failure could be fixture mismatch vs. tool bug).
- **Study notes:** Confirm expected post-test delta: whether a new group should be created, reused, or mapped by name.

### `gshadow` — `sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config:** `group:password:admins:members` entries mostly `*` (locked) with empty admin/member lists; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group-name parity with `group` is required; each group listed should have corresponding `gshadow` entry.
- **Integration role:** Ensures shadow-group metadata is present so `useradd`/group-handling paths run under realistic account database conditions.
- **Risks:** Inconsistency with `group` can trigger tool warnings/errors unrelated to named-primary-group semantics.
- **Study notes:** Watch whether the test asserts `gshadow` updates or only validates `group`/`passwd` changes.

### `passwd` — `sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture containing preexisting users before the test action.
- **Important symbols/config:** Includes `test1:x:1000:65534::/home/test1:/bin/sh`; primary GID is `65534` (`nogroup`) initially.
- **Dependencies:** `test1` entry must align with `shadow` entry; primary GID values depend on `group` definitions.
- **Integration role:** Provides the user-state starting point so the test can verify how named primary group assignment affects account records.
- **Risks:** If `test1` is already in target state, test may become non-diagnostic (false pass).
- **Study notes:** Compare pre/post `test1` GID and home/shell invariants to isolate just group-related behavior.

### `shadow` — `sources/base-system/shadow/tests/usertools/01/08_useradd_named_primary_group/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture for password-aging and lock state during the same test.
- **Important symbols/config:** `test1:!:@TODAY@:0:99999:7:::` uses `!` (locked password) and `@TODAY@` placeholder for last-change date.
- **Dependencies:** Username parity with `passwd`; placeholder substitution mechanism depends on test harness preprocessing.
- **Integration role:** Keeps account security metadata coherent while testing group-related user operations.
- **Risks:** If `@TODAY@` is not expanded correctly, deterministic comparisons can fail by date mismatch instead of logic error.
- **Study notes:** Verify harness behavior for token expansion and whether assertions normalize date fields.

