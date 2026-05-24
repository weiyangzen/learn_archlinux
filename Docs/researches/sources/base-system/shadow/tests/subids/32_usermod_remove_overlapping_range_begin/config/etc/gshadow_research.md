# Research: sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/gshadow

Source group: `group-007103-bdd04b6b1777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/group`
- **Purpose:** Group database fixture for a `usermod` subids test scenario.
- **Important symbols/configuration:** Defines many system groups plus test user/group `foo` (`gid 1000`), with `foo` present in several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must align with `passwd` (primary GIDs) and `gshadow` (group security metadata/membership views).
- **Integration role:** Provides initial group state before the test mutates subordinate ID mappings; ensures user/group identity is realistic.
- **Risks:** `group` vs `gshadow` membership/admin fields are not perfectly symmetric, so assertions must avoid assuming strict one-to-one member parity.
- **Study notes:** Focus on how `foo` is represented across group files; this often affects usermod behavior in integration tests.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `group` for the same fixture.
- **Important symbols/configuration:** Uses locked placeholders (`*`) broadly; some entries use `x` (`crontab`, `Debian-exim`). Includes admin/member fields for selected groups involving `foo`.
- **Dependencies:** Coupled with `group`; tools may consult both, depending on operation.
- **Integration role:** Ensures the test environment resembles a real `/etc` layout where group auth/admin/member metadata exists.
- **Risks:** Membership/admin differences from `group` can create false assumptions in tests that compare only one file.
- **Study notes:** Treat this as authoritative for gshadow semantics, not as a strict mirror of `group` membership text.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/passwd`
- **Purpose:** Account database fixture defining system users plus target user `foo`.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/false`; includes standard service accounts and `Debian-exim`.
- **Dependencies:** Must match `shadow` usernames and `group` primary GIDs (notably `foo` ↔ group `foo` gid 1000).
- **Integration role:** Supplies canonical UID/GID identity that subuid/subgid operations reference.
- **Risks:** Service-style shells (`/bin/false`) mean this is non-login-centric fixture data; tests should not assume interactive users.
- **Study notes:** `foo` is the only clear non-system test subject; center behavioral expectations on that account.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/shadow`
- **Purpose:** Password aging/auth fixture paired with `passwd`.
- **Important symbols/configuration:** Most accounts locked (`*`), `Debian-exim` and `foo` set to `!`; root has a hash and aging fields.
- **Dependencies:** Username list must match `passwd`.
- **Integration role:** Completes account state realism so `usermod` runs in a normal shadow-enabled environment.
- **Risks:** Locked-password states can hide unrelated auth-path behavior if tests accidentally cross into login/password logic.
- **Study notes:** For subid tests, this file is mostly background integrity data rather than the mutation target.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/subgid`
- **Purpose:** Initial subordinate GID allocation fixture.
- **Important symbols/configuration:** Single range for `foo`: start `100000`, count `10000` (effective span `100000-109999`).
- **Dependencies:** Bound to existing user `foo` from `passwd`.
- **Integration role:** Baseline subordinate group-ID map used by usermod subid range operations.
- **Risks:** Single-range setup may not expose multi-range merge/split edge cases for subgid in this specific case.
- **Study notes:** Compare with `subuid` asymmetry (two ranges there, one here) to infer test intent is likely UID-focused.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config/etc/subuid`
- **Purpose:** Primary mutation target for the overlapping-range-removal test case.
- **Important symbols/configuration:** Two non-contiguous ranges for `foo`: `100000:10000` and `200000:10000`.
- **Dependencies:** Requires `foo` account existence in `passwd`; processed by shadow’s subid parsing/update logic.
- **Integration role:** Enables testing partial deletion where a requested removal likely overlaps the **beginning** of an existing range (per test name), exercising trim/split behavior.
- **Risks:** Off-by-one handling at range boundaries is the key failure mode in this setup.
- **Study notes:** Track expected post-operation normalization rules: retained ranges, adjusted starts/counts, and ordering of resulting entries.

