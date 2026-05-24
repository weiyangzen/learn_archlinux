# Research: sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/data/shadow

Source group: `group-008187-86e6d4f59055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/data/group`

- **Purpose**: Group database fixture for a `usermod -u` regression test (`reset_new_faillog_entry`), providing deterministic GID/name/membership state.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test-specific `bar:x:10000:`.
  - `bar` group GID is `10000`, matching `bar` user’s primary GID in `passwd`.
  - Mostly empty member lists; only a few explicit memberships (for example `sys:x:3:root`).
- **Dependencies**:
  - Parsed by shadow-utils account/group handling code (group file semantics: `name:passwd:GID:members`).
  - Must stay consistent with `passwd` primary GIDs for correctness.
- **Integration role**:
  - Acts as baseline identity/group mapping while the test changes user UID and verifies faillog behavior.
  - Confirms group state is stable and not the variable under test.
- **Risks**:
  - Any accidental GID mismatch with `passwd` would create false failures unrelated to faillog reset logic.
  - Relying on many distro-like default groups can hide which entries are actually required by the test.
- **Study notes**:
  - Key test-relevant line is `bar:x:10000:`; most other groups are scaffolding realism.
  - No supplementary group membership for `bar`, simplifying UID-change side effects.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/data/passwd`

- **Purpose**: Passwd fixture defining account identities before `usermod -u` runs.
- **Important symbols/config**:
  - Test user: `bar:x:1000:10000::/home/bar:/bin/sh`.
  - Distinct UID/GID setup (`UID 1000`, `GID 10000`) helps verify UID-specific artifacts (like faillog entries).
  - Includes common system/service users for realistic namespace density.
- **Dependencies**:
  - Consumed by `usermod` test harness via passwd parsing (`name:passwd:UID:GID:GECOS:home:shell`).
  - Coupled to `group` (`GID 10000` for `bar`) and `shadow` (same login name must exist there).
- **Integration role**:
  - Primary source for current UID of `bar`, which `usermod -u` will mutate.
  - Provides controlled precondition for checking whether new UID gets a reset/clean faillog entry.
- **Risks**:
  - If `bar` UID were changed in fixture, expected faillog behavior assertions could break silently.
  - Service/system users may be unnecessary noise unless harness requires them.
- **Study notes**:
  - `bar` shell is `/bin/sh` (account is structurally normal), but password policy/auth state is handled in `shadow`.
  - This file alone does not encode faillog; it only anchors UID identity transitions.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/data/shadow`

- **Purpose**: Shadow password-aging/auth fixture paired with `passwd`, ensuring valid account records during UID mutation testing.
- **Important symbols/config**:
  - `bar:!:12977:0:99999:7:::` indicates locked password (`!`) with standard aging fields.
  - Most non-root accounts use `*` or `!`, avoiding interactive auth dependence in the test.
  - Root has a hash; others are disabled/locked.
- **Dependencies**:
  - Parsed by shadow-utils authentication/account management code (`name:passwd:lastchg:min:max:warn:inactive:expire:flag`).
  - Name alignment with `passwd` is required (`bar` exists in both).
- **Integration role**:
  - Supplies complete account metadata so `usermod` can operate in a realistic shadow-enabled environment.
  - Helps isolate test focus to UID/faillog semantics rather than password validity.
- **Risks**:
  - Missing or inconsistent `bar` entry vs `passwd` would invalidate test setup.
  - Aging defaults are old/static and could become brittle if parser behavior changes around edge values.
- **Study notes**:
  - `bar` being locked is likely intentional: test concerns identity bookkeeping, not login success.
  - No direct faillog content here; this file is a supporting prerequisite for account coherence.

