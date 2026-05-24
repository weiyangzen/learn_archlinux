# Research: sources/base-system/shadow/tests/newusers/56_locked_gshadow/config/etc/gshadow

Source group: `group-006811-653a4516fd7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/config/etc/group`

- **Purpose:** Static `/etc/group` fixture for `newusers` test case `56_locked_gshadow`; defines baseline group database before/after test actions.
- **Important symbols/configuration:** Standard `name:passwd:GID:members` format; mostly `passwd` field=`x` placeholders; includes system groups plus custom `myuser:x:424242:`; no explicit member list for `myuser`.
- **Dependencies:** Must stay consistent with `gshadow` group names and GIDs referenced by `passwd` primary group IDs (notably GID `424242`).
- **Integration role:** Provides group namespace and GID mapping that `newusers`/shadow tools read while validating user/group creation and lock semantics.
- **Risks:** Drift vs `gshadow` (missing/extra groups) can cause test failures unrelated to target behavior; empty member lists can be misread unless primary-group membership via `passwd` is understood.
- **Study notes:** `myuser` group exists once, and users can still belong via primary GID in `passwd` even if not listed in this file’s member column.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/config/etc/gshadow`

- **Purpose:** Companion secure group database fixture for the same test; likely central to the “locked gshadow” scenario.
- **Important symbols/configuration:** `name:passwd:admins:members`; most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, and `myuser` use `x` instead of `*`.
- **Dependencies:** Should mirror `/etc/group` group-name set exactly; interpreted by shadow utilities (`newusers`, `gpasswd`, parsers in shadow suite).
- **Integration role:** Encodes group password-lock state and is the likely control surface for this test’s expected behavior.
- **Risks:** Using both `*` and `x` introduces subtle semantics; if test expectations assume all locked entries, these three `x` entries are edge cases that can break assumptions.
- **Study notes:** No admins/members are populated here, so this fixture isolates password/lock-field behavior rather than membership-management behavior.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/config/etc/passwd`

- **Purpose:** Baseline account database fixture with system users plus a focused test cohort `myuser1`..`myuser7`.
- **Important symbols/configuration:** `name:x:UID:GID:gecos:home:shell`; all test users use primary GID `424242` (`myuser` group), UIDs `424242`..`424248`, `/home`, `/bin/bash`.
- **Dependencies:** Must align with `/etc/group` (`myuser` GID exists) and `/etc/shadow` (same usernames).
- **Integration role:** Supplies identity, UID/GID mapping, shell/home fields while password/aging details are delegated to `shadow`.
- **Risks:** If any `passwd` user is missing in `shadow`, account database integrity checks fail; shared GID across many users may hide per-user group membership issues.
- **Study notes:** This file intentionally separates identity structure from credential policy, enabling the test to focus on shadow/gshadow lock and aging behavior.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/config/etc/shadow`

- **Purpose:** Credential and password-aging fixture for users in this test set.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:flag`; system accounts mostly `*`; `Debian-exim` uses `!`; `myuser1`..`myuser7` share a hash but vary aging/expiry fields (`min/max/warn`, `inactive`, `expire`).
- **Dependencies:** Username parity with `/etc/passwd`; interpreted by shadow/newusers aging and lock logic.
- **Integration role:** Provides edge-case matrix for account aging/expiration parsing while group lock behavior is exercised via `gshadow`.
- **Risks:** Aging fields are easy to misparse (`inactive` vs `expire` positions); similar records (`myuser6`/`myuser7`) may create redundant coverage or accidental ambiguity in expected outcomes.
- **Study notes:** The `myuser*` rows are the main test payload: same credential hash, deliberately different policy fields to validate nuanced shadow-field handling rather than authentication differences.

