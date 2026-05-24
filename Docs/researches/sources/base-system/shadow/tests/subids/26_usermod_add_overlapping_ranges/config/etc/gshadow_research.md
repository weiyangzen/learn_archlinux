# Research: sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/gshadow

Source group: `group-007079-ee157b75c00d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `shadow` test case around `usermod` + subordinate ID range handling.
- **Important configuration/symbols:**
  - Test user `foo` exists as primary group `foo:x:1000:`.
  - Supplemental memberships for `foo` appear in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Mostly standard Debian-like system group map (low GIDs + `nogroup:65534`).
- **Dependencies/integration role:** Paired with `passwd/gshadow/shadow/subuid/subgid` to simulate a real local-account database that `usermod` operates on.
- **Risks/edge cases:** Membership data may intentionally differ from `gshadow`; tools that synchronize group and gshadow can behave differently if fixtures are not kept aligned.
- **Study notes:** Validate how tests treat authoritative membership source (`group` vs `gshadow`) before interpreting user/group side effects.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for group security/admin/member metadata.
- **Important configuration/symbols:**
  - Uses `*`/`x` password markers; no regular group passwords.
  - Contains admin/member entries for `foo` in some groups (e.g., `fax`, `cdrom`, `floppy`), with patterns not fully identical to `/etc/group`.
- **Dependencies/integration role:** Consumed with `/etc/group` by shadow utilities; needed when tools update both group databases.
- **Risks/edge cases:** Divergence from `/etc/group` can produce non-obvious behavior in membership resolution or update paths.
- **Study notes:** For this test family, track whether failures come from subid logic or group database reconciliation.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/passwd`
- **Purpose:** User/account identity fixture.
- **Important configuration/symbols:**
  - `foo:x:1000:1000::/home/foo:/bin/false` establishes target non-login user.
  - Standard system accounts present with expected UIDs/GIDs.
- **Dependencies/integration role:** Provides canonical UID/GID identity for `foo`, which subordinate ID mappings in `subuid/subgid` attach to.
- **Risks/edge cases:** If test tools assume interactive shells/home readiness, `foo`’s `/bin/false` may block unrelated flows.
- **Study notes:** `foo` is clearly local-file backed (not NSS remote), minimizing external lookup variability.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture matching `/etc/passwd`.
- **Important configuration/symbols:**
  - `foo:!:` and `Debian-exim:!:` are locked.
  - Root has a real hash; others mostly `*` disabled.
- **Dependencies/integration role:** Ensures account records are structurally complete so `usermod` operations run in realistic account DB state.
- **Risks/edge cases:** Lock markers (`!` vs `*`) can trigger slightly different semantics in some tools; not central to subid overlap logic but can affect setup scripts.
- **Study notes:** Aging fields are uniform legacy-style values; likely not the variable under test.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/subgid`
- **Purpose:** Initial subordinate GID allocation fixture for `foo`.
- **Important configuration/symbols:**
  - Two ranges: `100000:10000` and `200000:10000`.
  - Non-overlapping baseline ranges for same owner.
- **Dependencies/integration role:** Primary input for `usermod --add-subgids`/related parsing and overlap validation logic.
- **Risks/edge cases:** Multiple extents for one user exercise range-merge/overlap detection complexity.
- **Study notes:** Given test name, expected action is likely attempting to add a new range that intersects one of these extents.

### `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config/etc/subuid`
- **Purpose:** Initial subordinate UID allocation fixture mirroring `subgid`.
- **Important configuration/symbols:**
  - Same two ranges for `foo`: `100000:10000`, `200000:10000`.
- **Dependencies/integration role:** Companion to `subgid` for unified subid behavior checks across UID/GID code paths.
- **Risks/edge cases:** If implementation validates UID and GID overlaps differently, this mirror setup helps expose path inconsistencies.
- **Study notes:** Symmetric `subuid/subgid` fixtures indicate the test likely expects parallel rejection/acceptance behavior for both domains.

