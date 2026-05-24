# Research: sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005779-311d26b2fd5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test case focused on member-list updates when the corresponding shadow-group record is missing.
- **Important symbols/config:**
  - Standard system groups plus test-relevant entries: `users:*:100:` and `foo:x:1000:`.
  - Group record format: `name:passwd:GID:members`.
  - `users` uses `*` in passwd field (locked/no usable group password), empty member list.
- **Dependencies:** Parsed together with `gshadow`; UID/GID consistency relies on `passwd`.
- **Integration role:** Primary writable group database that `gpasswd` should mutate during `-M`/member-list operations.
- **Risks:** `group`/`gshadow` divergence is intentional here; tooling that assumes strict one-to-one records may fail or auto-create inconsistent entries.
- **Study notes:** Key signal is that `users` exists here but not in `gshadow`, matching the test name `no_shadow_group`.

### `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow`
- **Purpose:** Shadow-group fixture used to validate behavior when a target group has no shadow-group entry.
- **Important symbols/config:**
  - Format: `name:passwd:admins:members`.
  - Contains most groups from `/etc/group`, including `foo`, but **omits `users`**.
  - `crontab` and `Debian-exim` use `x` in gshadow password field; many others use `*`.
- **Dependencies:** Consumed by shadow-utils group management path (`gpasswd`/`grpck`-style logic).
- **Integration role:** Controls whether `gpasswd` can update shadow member/admin fields or must handle absent shadow record fallback/creation behavior.
- **Risks:** Missing `users` entry can trigger edge-path logic; regressions here often cause partial updates (group changed, gshadow not created/updated).
- **Study notes:** This omission is the central fixture condition for the test scenario.

### `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/passwd`
- **Purpose:** User/account fixture providing principals that can be referenced in group member operations.
- **Important symbols/config:**
  - Includes standard system users and test user `foo:x:1000:1000:::/bin/false`.
  - Format: `name:x:UID:GID:gecos:home:shell`.
  - Service accounts mostly `/bin/sh`; non-login examples include `/bin/false`.
- **Dependencies:** Cross-referenced by group tools when validating member names and primary GIDs.
- **Integration role:** Ensures `gpasswd` member-list changes can be checked against existing accounts.
- **Risks:** If target member usernames are absent here, failures could be username-validation related rather than shadow-group-missing behavior.
- **Study notes:** `foo` user aligns with `foo` group, useful for deterministic member-edit tests.

### `sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for account existence completeness in test environment.
- **Important symbols/config:**
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a hash; many system users are `*`; `Debian-exim` and `foo` are `!` (locked).
- **Dependencies:** Works with `passwd`; not the direct target of group-member updates.
- **Integration role:** Provides realistic account database state so failures isolate to group/gshadow handling instead of missing auth files.
- **Risks:** Minimal direct risk for this case, but malformed shadow lines could break NSS/parsing and mask group-tool behavior.
- **Study notes:** Presence of full shadow data indicates this test isolates **group-shadow inconsistency**, not user-password edge cases.

