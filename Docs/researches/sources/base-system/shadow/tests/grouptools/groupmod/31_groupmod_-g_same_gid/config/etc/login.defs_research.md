# Research: sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/login.defs

Source group: `group-006275-18c50788b3b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/group`
- **Purpose:** Baseline group database for a `groupmod -g` test where target GID is expected to be “same as current” (likely a no-op/allowed path).
- **Important symbols/config:** Standard system groups plus `foo:x:1000:` as the only high, non-system test group entry.
- **Dependencies:** Parsed by shadow `groupmod` via libc/NSS file backend; consistency expected with `/etc/gshadow` and user primary GIDs in `/etc/passwd`.
- **Integration role:** Primary source of truth for group names↔GIDs in this fixture; test assertions likely compare pre/post line for `foo`.
- **Risks:** If test mutates `foo` unexpectedly, it can create conflicts with `GID_MIN=100` policy space or diverge from gshadow.
- **Study notes:** Presence of many canonical Debian groups reduces false positives by simulating realistic collision checks.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/gshadow`
- **Purpose:** Shadow group companion file matching the `group` fixture during `groupmod` execution.
- **Important symbols/config:** Most entries are `*`-locked; `crontab`/`Debian-exim` use `x`; `foo:*::` exists and must stay name-aligned with `/etc/group`.
- **Dependencies:** Consumed by shadow tools when updating group metadata; relies on strict name parity with `/etc/group`.
- **Integration role:** Validates that a GID-only operation does not corrupt or desync secure group metadata.
- **Risks:** Any rename/removal mismatch between `group` and `gshadow` can cause tool failure or post-test inconsistency.
- **Study notes:** No admins/members listed, so behavior under test is isolated to structural update logic.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/login.defs`
- **Purpose:** Policy/config context for shadow utilities in test environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `USERGROUPS_ENAB yes`, password-aging defaults.
- **Dependencies:** Read by shadow suite (`groupadd/groupmod/useradd/...`) for defaults and validation bounds.
- **Integration role:** Supplies guardrails so `groupmod -g` behavior is evaluated under deterministic limits.
- **Risks:** If parser behavior changes, ignored/obsolete keys could emit warnings and affect strict test harnesses.
- **Study notes:** Target test GID (`1000`) is inside allowed range, so failures should not be due to policy bounds.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/passwd`
- **Purpose:** User account baseline for checking side effects of group changes.
- **Important symbols/config:** System users mapped to low GIDs; no user has primary GID `1000`; `Debian-exim` is non-login (`/bin/false`).
- **Dependencies:** Coupled with `/etc/group` for primary group resolution and with `/etc/shadow` for auth metadata.
- **Integration role:** Ensures `groupmod` test can verify that same-GID modifications do not require rewriting user records.
- **Risks:** If tool incorrectly propagates changes, passwd may be touched despite no affected primary GID linkage.
- **Study notes:** Absence of `foo` user and no `gid=1000` principal makes this a clean no-op candidate fixture.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/shadow`
- **Purpose:** Password shadow baseline accompanying `/etc/passwd` in the fixture.
- **Important symbols/config:** Locked/service accounts mostly `*`; `Debian-exim` uses `!`; root has hash and standard aging fields.
- **Dependencies:** Name-synchronized with `/etc/passwd`; used by auth/account tools but not directly by group GID mutation logic.
- **Integration role:** Completes realistic `/etc` state so shadow utilities run in a normal environment during test.
- **Risks:** Username drift vs `/etc/passwd` would break account database integrity and can fail unrelated setup steps.
- **Study notes:** Since test scope is group GID update, this file mainly acts as environmental completeness, not active mutation target.

