# Research: sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/gshadow

Source group: `group-007051-78e822eb70bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `shadow` test case `19_useradd_locked_subuid`, providing a realistic Debian-like group database before `useradd` runs.
- **Important symbols/config:** `name:x:GID:members` format; includes core system groups (`root`, `daemon`, `shadow`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`).
- **Dependencies:** Must stay numerically consistent with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names.
- **Integration role:** Input state for account/group management logic; test likely checks that subid-related behavior does not break normal group handling.
- **Risks:** Any GID/name mismatch against `passwd`/`gshadow` can cause false failures unrelated to subid locking behavior.
- **Study notes:** Membership lists are mostly empty, minimizing unrelated side effects; `sys`/`adm`/`lp` include explicit members for realism.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture to `/etc/group`.
- **Important symbols/config:** `group:passwd:admins:members`; mostly `*` (no valid group password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies:** Group names must align 1:1 with `/etc/group`.
- **Integration role:** Ensures tools touching group metadata see a complete auth DB pair (`group` + `gshadow`) during test execution.
- **Risks:** Divergence from `/etc/group` entries can trigger parser or update-path errors that mask subid test intent.
- **Study notes:** Conservative locked/default values indicate the fixture is focused on account/subid paths, not group-password workflows.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture with only system/service users, no regular login users pre-created.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; `x` indicates shadowed passwords; service shells mostly `/bin/sh`, with `Debian-exim` using `/bin/false`.
- **Dependencies:** UID/GID pairs must match `/etc/group`; password field semantics depend on `/etc/shadow`.
- **Integration role:** Starting identity database for `useradd` test; likely validates creation behavior when subuid/subgid are locked/absent.
- **Risks:** Adding/removing users here changes UID allocation baseline and can alter test determinism.
- **Study notes:** Absence of non-system users suggests the test expects `useradd` to allocate next normal UID and handle subid files from empty state.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most accounts use `*` (locked/no login), `Debian-exim:!` (explicitly locked), `root` has a test hash.
- **Dependencies:** Usernames must match `/etc/passwd`.
- **Integration role:** Prevents auth-related code paths from failing due to missing shadow data while testing subid behavior.
- **Risks:** Hash/lock marker semantics (`*` vs `!`) are implementation-sensitive; changing them may affect account-lock assertions.
- **Study notes:** Aging fields are uniform (`0:99999:7`) to keep focus off password-expiry logic.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/subgid`
- **Purpose:** Empty initial subordinate GID mapping file.
- **Important symbols/config:** No entries.
- **Dependencies:** Consumed by shadow subid allocation/locking logic together with `/etc/subuid`.
- **Integration role:** Key precondition for this test name (`locked_subuid`): validates behavior when subordinate ID DB starts empty.
- **Risks:** If test harness expects file presence vs absence semantics, changing empty-file handling could alter outcomes.
- **Study notes:** Empty content strongly implies the test exercises creation/allocation or lock-failure paths from zero mappings.

## FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config/etc/subuid`
- **Purpose:** Empty initial subordinate UID mapping file.
- **Important symbols/config:** No entries.
- **Dependencies:** Paired with `/etc/subgid`; affected by `useradd` subid policy/config and lock handling.
- **Integration role:** Primary fixture for verifying `useradd` behavior around subordinate UID assignment under locked/contended conditions.
- **Risks:** Any pre-populated mapping would fundamentally change what the case is testing (allocation vs conflict/append).
- **Study notes:** Together with populated passwd/group DBs, isolates subid logic as the variable under test.

