# Research: sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/newusers.list

Source group: `group-006791-128cdc3ba501`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/group`
- **Purpose:** Fixture `/etc/group` state for a `newusers` regression covering many system-account creations with mixed explicit/implicit GIDs.
- **Important symbols/config:** Canonical system groups plus test groups `foo`, `fooo`, `foo1`…`foo15` with deliberately varied GIDs (`986`–`999`, `2000`, `3005`, `61000`, `63000`, `65535`).
- **Dependencies:** Paired with `passwd`, `gshadow`, `newusers.list`, `shadow`; interpreted by shadow test harness as input/expected group database.
- **Integration role:** Provides existing group namespace so `newusers` can resolve named GID references (for example `foo1a`) and decide whether to reuse/create groups.
- **Risks:** Off-by-one/system-range allocation bugs are easy to miss because IDs are sparse and non-monotonic; collisions near high values (`65535`) are intentionally stressy.
- **Study notes:** Presence/absence of specific groups is meaningful (`foo1b` absent here, but user exists in expected `passwd`), useful for validating group resolution semantics.

### `sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/gshadow`
- **Purpose:** Companion fixture for `/etc/gshadow` consistency with `group`.
- **Important symbols/config:** Most entries use `*` (locked/no group password), while some test groups use `x` (`crontab`, `Debian-exim`, `foo`, `fooo`) to preserve mixed real-world states.
- **Dependencies:** Must stay name-aligned with `group`; used by account-management tools that require synchronized group/gshadow sets.
- **Integration role:** Verifies `newusers` flow does not break shadow-group metadata while adding many users/groups.
- **Risks:** Name drift versus `group` can invalidate test intent or cause unrelated failures.
- **Study notes:** No member/admin lists are populated, so this test isolates identity creation, not group membership management.

### `sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/newusers.list`
- **Purpose:** Input batch for `newusers`, exercising parser and allocator behavior across 15 users.
- **Important symbols/config:** Colon fields include mixed UID/GID forms: empty, numeric (`2000`, `3000`, `62000`), and symbolic (`foo1`, `foo1a`); shells are `/bin/sh`; gecos is uniform.
- **Dependencies:** Consumed by `newusers`; outcomes validated against expected `passwd`/`shadow`/`group`/`gshadow`.
- **Integration role:** Core stimulus for this test: combines explicit IDs with auto-assignment pressure in system-user space.
- **Risks:** Ambiguity in name-vs-number handling (for UID/GID fields) and allocation order can cause distro/config-sensitive regressions.
- **Study notes:** `foo1a` and `foo1b` lines specifically probe symbolic ID resolution (`uid=foo1`, `gid=foo1a`).

### `sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/passwd`
- **Purpose:** Expected resulting `/etc/passwd` after processing `newusers.list`.
- **Important symbols/config:** Shows final UID/GID decisions for each test account (`foo1`…`foo15`), including auto-assigned low IDs and preserved explicit high IDs.
- **Dependencies:** Must correspond to `group` IDs and `shadow` account entries.
- **Integration role:** Primary assertion target for identity mapping correctness (UID/GID assignment, gecos/home/shell fields).
- **Risks:** If login.defs/system UID policy changes, expected auto-assigned IDs may drift and produce brittle failures.
- **Study notes:** Useful for reverse-engineering allocator behavior under fragmented occupied IDs; compare auto-assigned users (`foo3`, `foo6`, etc.) against preexisting occupied ranges.

### `sources/base-system/shadow/tests/newusers/49_multiple_system_users/data/shadow`
- **Purpose:** Expected `/etc/shadow` after batch creation, including password and aging fields.
- **Important symbols/config:** Existing static hashes for baseline users; test placeholders `@PASS_DES ...@` and `@TODAY@` indicate harness-time substitution for encrypted password and current day.
- **Dependencies:** Tightly coupled to `newusers.list` plaintext passwords and test harness macro expansion.
- **Integration role:** Validates password-setting path and date/aging defaults for newly created system users.
- **Risks:** Hash algorithm/prefix differences or date substitution mismatches can fail tests even if UID/GID logic is correct.
- **Study notes:** New test users all expect `0:99999:7` aging defaults; this isolates creation semantics from password-expiry policy customization.

