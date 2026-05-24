# Research: sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/login.defs

Source group: `group-004637-9aeec3f254d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/group`
- **Purpose:** Group database fixture for the `chage` interactive invalid-date test environment.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; no explicit members in any group entry.
- **Dependencies:** Must stay name/GID-consistent with `etc/gshadow`; primary GIDs referenced by `etc/passwd` should ideally exist here.
- **Integration role:** Provides NSS/group context when `chage` runs in a sandboxed rootfs-like config tree.
- **Risks:** Test users in `passwd` use GID `424242`, which is not defined here; this can be benign for `chage` but may confuse tooling that validates group existence.
- **Study notes:** Treat as mostly supporting fixture data, not the core date-validation logic surface.

## `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/gshadow`
- **Purpose:** Shadow-group counterpart to `etc/group` for complete account DB fixtures.
- **Important symbols/config:** Mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Group names must mirror `etc/group` exactly.
- **Integration role:** Ensures shadow utilities that touch group shadow metadata can run without missing-file inconsistencies.
- **Risks:** Any drift from `etc/group` entries can cause parsing or lookup inconsistencies in broader test runs.
- **Study notes:** Not likely central to invalid-date behavior, but necessary for realistic environment completeness.

## `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/login.defs`
- **Purpose:** Baseline shadow/login policy config used by account-management tools in tests.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, plus standard Debian-style defaults.
- **Dependencies:** Consumed by shadow suite tools; interacts with PAM behavior in real systems (many options marked obsolete-by-PAM).
- **Integration role:** Provides deterministic defaults so `chage` behavior is tested against known policy settings.
- **Risks:** Large file with many non-relevant defaults; future edits may accidentally alter unrelated behavior across tests.
- **Study notes:** For this case, focus on password-aging defaults and ignore legacy/obsolete commented blocks.

## `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/passwd`
- **Purpose:** User account fixture set, including multiple synthetic users for aging-state scenarios.
- **Important symbols/config:** `myuser1`..`myuser7` with UIDs `424242`..`424248`, shared primary GID `424242`, shell `/bin/bash`.
- **Dependencies:** Usernames must map to `etc/shadow`; primary GID should ideally map in `etc/group` (not present here).
- **Integration role:** Supplies identities that `chage` targets during interactive input validation flows.
- **Risks:** Missing group definition for GID `424242` may be tolerated but is an environment inconsistency.
- **Study notes:** The synthetic users are the meaningful test actors; system users are mostly background noise.

## `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config/etc/shadow`
- **Purpose:** Core aging/expiration fixture data for testing `chage` interactive handling of date-related fields.
- **Important symbols/config:**  
  - Field layout: `login:hash:lastchg:min:max:warn:inactive:expire:flag`.  
  - `myuser1` baseline aging values.  
  - `myuser2` non-default min/max/warn values.  
  - `myuser3`/`myuser4` set `expire` to `0` and `1`.  
  - `myuser5` sets `inactive=0`; `myuser6`/`myuser7` set `inactive=1`.
- **Dependencies:** Must align usernames with `etc/passwd`; interpreted together with policy defaults from `login.defs`.
- **Integration role:** Primary input surface for `chage` date parsing, display, and interactive update logic.
- **Risks:** Uses legacy MD5 hashes (`$1$`) and mixed edge-case numeric values; fine for tests but not production-safe semantics.
- **Study notes:** This is the key file to reason about invalid-date prompts and boundary handling (epoch-day style numeric date fields).

