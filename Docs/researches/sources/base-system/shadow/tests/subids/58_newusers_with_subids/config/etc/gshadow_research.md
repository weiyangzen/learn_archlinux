# Research: sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/gshadow

Source group: `group-007207-ad3d38fea0dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `58_newusers_with_subids` test scenario.
- **Important symbols/config:** Standard `name:x:GID:members` format; broad set of system groups plus `users` (100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides deterministic group namespace before running `newusers` + subordinate ID logic.
- **Risks:** Any UID/GID drift vs `passwd`/`gshadow` can cause test failures unrelated to subid behavior.
- **Study notes:** No explicit members listed; this fixture appears focused on structural validity, not membership edge cases.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config:** `name:passwd:admins:members`; most entries use `*` (locked/no valid group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group names should mirror `/etc/group` exactly for parser and consistency checks.
- **Integration role:** Ensures group-shadow files exist and are parseable during account/group operations in tests.
- **Risks:** Mismatch with `/etc/group` would likely surface as account-management errors that mask subid test intent.
- **Study notes:** Empty admin/member fields keep fixture minimal and deterministic.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/passwd`
- **Purpose:** Baseline account database for test execution.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; includes system users and `Debian-exim` with `/bin/false`.
- **Dependencies:** Primary GIDs reference `/etc/group`; password data delegated to `/etc/shadow` via `x`.
- **Integration role:** Starting user state against which `newusers` behavior (including subordinate IDs) is validated.
- **Risks:** UID/GID or shell/home anomalies could alter code paths and confound subid-focused assertions.
- **Study notes:** No regular human user baseline beyond root; fixture is system-account heavy.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/shadow`
- **Purpose:** Password-aging and lock-state fixture aligned to `/etc/passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most entries use `*` (locked), `Debian-exim` uses `!` (disabled), root has empty hash field.
- **Dependencies:** Username set must match `/etc/passwd`.
- **Integration role:** Allows account tools to run with a complete shadow database during the test.
- **Risks:** Empty root hash is security-sensitive in real systems, but here likely intentional fixture data; still a potential source of unexpected auth semantics if reused outside test scope.
- **Study notes:** Aging fields are uniform, minimizing non-subid variability.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/subgid`
- **Purpose:** Initial subordinate GID mapping file.
- **Important symbols/config:** Empty file (no `name:start:count` entries).
- **Dependencies:** Consumed by shadow subid allocation/validation logic.
- **Integration role:** Establishes “no pre-existing subordinate GIDs” baseline for `newusers` behavior.
- **Risks:** Test expectations must account for generation/append behavior from an empty state.
- **Study notes:** This is a key fixture choice for isolating allocation logic.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/subuid`
- **Purpose:** Initial subordinate UID mapping file.
- **Important symbols/config:** Empty file (no `name:start:count` entries).
- **Dependencies:** Consumed by shadow subid allocation/validation logic.
- **Integration role:** Pairs with empty `subgid` to test first-time subordinate range creation.
- **Risks:** If test harness assumes pre-seeded ranges, empty input can trigger different code paths.
- **Study notes:** Critical for validating default-range assignment behavior by `newusers`.

