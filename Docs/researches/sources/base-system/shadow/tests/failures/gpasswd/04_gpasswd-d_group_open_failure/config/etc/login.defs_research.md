# Research: sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/login.defs

Source group: `group-005233-f92783e09072`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/group`
- **Purpose:** Static group database fixture for a `gpasswd -d` failure scenario (`group_open_failure`), giving `gpasswd` realistic `/etc/group` content.
- **Important symbols/config:** `users:x:100:foo` is the key membership line likely targeted by `gpasswd -d`; `foo:x:1000:` defines a separate group named `foo`.
- **Dependencies:** Parsed by shadow tools (`gpasswd`, `newgrp`, `grpck`) via libc/NSS `files` backend semantics.
- **Integration role:** Test harness likely mounts/copies this as `config/etc/group` inside an isolated root to make behavior deterministic.
- **Risks/edge cases:** Member `foo` appears in `users` group, but no `foo` user exists in provided `passwd`; this can trigger user-resolution edge paths.
- **Study notes:** Verify whether the test asserts failure before/after membership mutation, and whether `group` write/open failure is simulated externally (permissions/FD fault injection), not by file contents.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture matching `/etc/group` names for shadow-group operations.
- **Important symbols/config:** `users:*::foo` mirrors `users` membership; `foo:*::` mirrors group existence; many system groups use locked marker `*`.
- **Dependencies:** `gpasswd` commonly updates both `group` and `gshadow`; consistency checks depend on synchronized entries.
- **Integration role:** Enables test coverage for dual-file update logic and error handling when one DB cannot be opened/updated.
- **Risks/edge cases:** Mixed password markers (`*` and `x`) exist (`crontab`, `Debian-exim` use `x`), useful for parser tolerance but can mask fixture drift if unsynchronized.
- **Study notes:** In failure-path tests, confirm whether expected behavior is rollback/no partial write across `group` and `gshadow`.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/login.defs`
- **Purpose:** Full `login.defs` baseline so shadow utilities run with explicit defaults in the test environment.
- **Important symbols/config:** `UID_MIN 1000`, `GID_MIN 100`, `SYSLOG_SG_ENAB yes`, `PASS_*` aging values, `USERGROUPS_ENAB yes`, `ENV_PATH/ENV_SUPATH`.
- **Dependencies:** Read by multiple shadow tools at runtime for policy and logging defaults.
- **Integration role:** Stabilizes environment-dependent behavior; prevents host-machine config from influencing test outcomes.
- **Risks/edge cases:** Many options are PAM-obsoleted comments; mostly non-impactful here, but could differ across shadow versions if parsing rules change.
- **Study notes:** For this specific `gpasswd -d` open-failure case, `login.defs` is likely supportive context, not the primary trigger.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/passwd`
- **Purpose:** User account fixture for identity resolution during group-member operations.
- **Important symbols/config:** Contains system users plus `Debian-exim`; notably **no `foo` user entry**.
- **Dependencies:** Used with `/etc/shadow` and NSS `files` lookup by shadow tools.
- **Integration role:** Defines account universe against which group members are validated or reported.
- **Risks/edge cases:** `users` group member `foo` in `/etc/group` lacks corresponding passwd entry, intentionally exercising non-existent-member handling.
- **Study notes:** Check whether test expects `gpasswd -d foo users` to fail due to open failure regardless of account existence.

### `sources/base-system/shadow/tests/failures/gpasswd/04_gpasswd-d_group_open_failure/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config:** `root` has a hash; most system accounts are locked (`*`); `Debian-exim` is disabled (`!`).
- **Dependencies:** Parsed by login/shadow stack; indirectly relevant for privilege/auth assumptions during tool execution.
- **Integration role:** Completes minimal realistic `/etc` auth dataset so test root is self-consistent.
- **Risks/edge cases:** Historical hash format in fixture is fine for tests but insecure by modern standards; not functionally central to group-open failure.
- **Study notes:** No `foo` user shadow entry aligns with missing passwd `foo`, reinforcing that `foo` is only a group/member token in this fixture.

