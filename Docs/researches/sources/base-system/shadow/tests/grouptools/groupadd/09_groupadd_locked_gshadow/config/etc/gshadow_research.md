# Research: sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/gshadow

Source group: `group-006043-682232ba45d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/group`
- **Purpose:** Fixture `group` database for the `groupadd` test case `09_groupadd_locked_gshadow`; defines baseline groups/GIDs before test actions.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:members`. Most groups use `x` in password field (shadowed group password). Includes system and service groups (`root`, `daemon`, `shadow`, `nogroup`, `crontab`, `Debian-exim`).
- **Dependencies:** Must stay name-aligned with `gshadow`; GIDs should align with primary GIDs used in `passwd`.
- **Integration role:** Input state for `groupadd`/`grpck` logic; likely used to verify behavior when group shadow handling is restricted/locked.
- **Risks:** Any group name/GID drift vs `gshadow` or `passwd` can make test failures ambiguous (integrity error vs behavior under test).
- **Study notes:** Track additions/removals in this file alongside `gshadow` updates to confirm tool keeps both files consistent.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/gshadow`
- **Purpose:** Fixture `gshadow` database paired to the above `group` file for the locked-gshadow scenario.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`. Most entries use `*` (commonly locked/disabled group password). Notable exceptions: `crontab` and `Debian-exim` use `x`.
- **Dependencies:** One-to-one entry correspondence with `/etc/group` names is expected; group tooling often requires synchronized records.
- **Integration role:** Central to this test’s theme: behavior when `gshadow` is not normally writable/usable for password updates, while `groupadd` still manipulates group metadata.
- **Risks:** Mixed password markers (`*` vs `x`) may trigger different code paths; if intentional, this is good coverage, but it can obscure assertions if not explicitly checked by test logic.
- **Study notes:** Verify what the test asserts for new group creation: whether a `gshadow` entry is created, skipped, or errors when locked conditions are simulated.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/passwd`
- **Purpose:** Minimal user account fixture supporting group-related operations in an isolated test root.
- **Important symbols/configuration:** `/etc/passwd` format `user:x:UID:GID:gecos:home:shell`; system/service users only, with expected service GIDs (`www-data:33`, `Debian-exim:102`, etc.).
- **Dependencies:** Primary GIDs should exist in `/etc/group`; usernames map to password states in `/etc/shadow`.
- **Integration role:** Provides consistent identity namespace so group commands can resolve existing users/groups without relying on host system accounts.
- **Risks:** Missing/incorrect UID-GID mappings can break setup validity and cause side effects unrelated to locked `gshadow` behavior.
- **Study notes:** This file appears static support data; if test touches memberships, check whether it expects only group DB changes or also user/group linkage changes.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `passwd`, ensuring complete account DB state in the test environment.
- **Important symbols/configuration:** `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most service users are locked with `*`; `Debian-exim` uses `!`; `root` has a real hash.
- **Dependencies:** Username set must match `passwd`; account lock markers should be interpreted consistently by shadow utilities.
- **Integration role:** Mostly environmental completeness for NSS/auth tools invoked during group tests; not the primary target of `groupadd`, but required for realistic `/etc` state.
- **Risks:** Real hash material for `root` is test-fixture legacy; low runtime risk in isolated tests but unnecessary sensitivity if fixtures are reused broadly.
- **Study notes:** Confirm whether the harness ever validates `shadow` integrity (`pwck`) during this case; otherwise this file is likely inert support context.

