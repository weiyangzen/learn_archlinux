# Research: sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/gshadow

Source group: `group-006264-02aaec52f546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `groupmod` usage tests.
- **Important symbols/config:** Standard `name:x:GID:members` records; mostly system groups (`root`, `daemon`, `sudo`, etc.), plus `crontab` (GID 101) and `Debian-exim` (GID 102). Member lists are empty for all entries.
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role:** Primary mutation target for `groupmod` operations (rename group, change GID, etc.).
- **Risks:** If a test changes group name/GID without synchronizing related files, fixture consistency breaks; empty member lists reduce coverage of supplementary-membership behavior.
- **Study notes:** This file is the canonical group namespace in this fixture.

## `sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config:** `name:passwd:admins:members` format; most passwords are `*` (locked/no direct group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group names should match `/etc/group` one-to-one.
- **Integration role:** Verifies `groupmod` updates propagate to shadow-group metadata, not only `/etc/group`.
- **Risks:** Name mismatches with `/etc/group` can cause failures in tools expecting synchronized group and gshadow databases; differing password markers (`*` vs `x`) may be intentional and should not be normalized blindly.
- **Study notes:** Track how tests treat gshadow password marker preservation during group modifications.

## `sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/passwd`
- **Purpose:** User account fixture providing UID/GID mappings impacted by group changes.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; includes service accounts and `Debian-exim` (UID/GID 102), `nobody` (65534), and `root` (0).
- **Dependencies:** Primary GID column depends on valid group IDs in `/etc/group`.
- **Integration role:** Used to validate effects of GID changes on user primary-group references.
- **Risks:** GID updates in `/etc/group` may require corresponding updates or validation logic here; fixture has no normal interactive users besides `root`, so user-facing edge cases are limited.
- **Study notes:** Useful for checking numeric-ID consistency, not supplementary group membership (which is empty in `/etc/group`).

## `sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:** `name:passwd:lastchg:min:max:warn:inactive:expire:flag`; `root` has a hash, many accounts are `*`, `Debian-exim` is `!`.
- **Dependencies:** Account names must align with `/etc/passwd`.
- **Integration role:** Mostly contextual for full account database realism; `groupmod` is not expected to directly edit this file.
- **Risks:** Legacy hash style in fixture may trigger security-tool warnings if reused outside tests; username drift from `/etc/passwd` would break account database integrity.
- **Study notes:** Treat as stability guardrail: ensure group-related tests do not accidentally touch user-shadow state.

