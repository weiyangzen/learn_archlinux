# Research: sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/gshadow

Source group: `group-007059-650de5a2cb28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/group`
- **Purpose:** Baseline group database fixture for a Shadow test case that exercises `usermod` subid behavior.
- **Important symbols/config:** Standard `name:x:GID:members` format. Includes system groups plus test principal `foo:x:1000:` and memberships such as `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies:** Must align with `passwd` (primary GIDs), and with `gshadow` for group membership/admin consistency.
- **Integration role:** Provides pre-operation authorization/group context before `usermod` runs and potentially updates account metadata.
- **Risks:** Membership mismatches vs `gshadow` can produce ambiguous behavior in tools that prefer one source; fixture relies on legacy mixed memberships that may hide parsing edge cases.
- **Study notes:** Track `foo`-related group lines as control points when validating whether subid creation is isolated from group data.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group`.
- **Important symbols/config:** `group:passwd:admins:members` format. Most entries are locked (`*`), with some `x` (`crontab`, `Debian-exim`). `foo` appears in selected member/admin fields.
- **Dependencies:** Coupled to `group`; discrepancies are meaningful in tests that check merge/reconciliation logic.
- **Integration role:** Supplies secure group metadata used by Shadow utilities during account modifications.
- **Risks:** Clear inconsistencies with `group` (for example member presence differs for some groups) can cause tool-dependent outcomes if not explicitly intended by the test.
- **Study notes:** Confirm whether this case intentionally tolerates `group`/`gshadow` divergence or expects normalization as part of setup.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/passwd`
- **Purpose:** Baseline account database for the test environment.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`. Test user `foo:x:1000:1000::/home/foo:/bin/false`; many system users included; `nobody` present with 65534.
- **Dependencies:** Must align with `group` (matching primary GIDs) and `shadow` (same account names).
- **Integration role:** Primary identity source that `usermod` targets when mutating user properties and creating subid ranges.
- **Risks:** Non-login shells (`/bin/false`) are fine for fixture use but can mask flows requiring interactive login assumptions.
- **Study notes:** `foo` UID/GID 1000 is the likely operation target; verify post-test that only intended identity/subid files change.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/shadow`
- **Purpose:** Password aging/authentication fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most service users locked (`*`), `Debian-exim` and `foo` disabled (`!`), root has a hash.
- **Dependencies:** One-to-one username mapping with `passwd`.
- **Integration role:** Ensures account states are realistic enough for Shadow tooling while preventing normal logins for test users.
- **Risks:** Presence of a real-looking root hash in test data is sensitive if reused outside isolated fixtures.
- **Study notes:** For subid-focused tests, shadow entries should remain unchanged; treat any modifications here as possible regression noise.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/subgid`
- **Purpose:** Initial subordinate GID allocation file for the test.
- **Important symbols/config:** Empty file (no preexisting subordinate ranges).
- **Dependencies:** Consumed by `usermod`/libsubid logic when creating new subordinate ID ranges.
- **Integration role:** Establishes “no prior subgid allocations” baseline.
- **Risks:** Empty-state handling is a common edge case (file creation, first-line formatting, lock/update behavior).
- **Study notes:** After execution, expect exactly one new range for target user/group unless policy dictates both user+group entries.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config/etc/subuid`
- **Purpose:** Initial subordinate UID allocation file for the test.
- **Important symbols/config:** Empty file (no preexisting subordinate ranges).
- **Dependencies:** Parsed/updated by `usermod` subid allocation path.
- **Integration role:** Core baseline for the “create subuid range” scenario.
- **Risks:** First-write behavior can expose bugs in range start selection, collision checks, or newline/atomic update handling.
- **Study notes:** Validate generated entry format (`name:start:count`), range uniqueness, and deterministic allocation policy in this test suite.

