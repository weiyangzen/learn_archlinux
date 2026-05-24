# Research: sources/base-system/shadow/tests/grouptools/groupmod/25_groupmod_change_gid_change_primary_group_error_locked_passwd/config/etc/login.defs

Source group: `group-006254-4cea720ce556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for a `groupmod` test case focused on GID change behavior.
- **Important symbols/config:** Contains standard system groups plus `Debian-exim:x:102:` and `foo:x:1000:`. `foo` exists only as a group (no matching user in `passwd`).
- **Dependencies:** Must stay aligned with `gshadow` entries and with users’ primary GIDs in `passwd` (notably gid `102` for `Debian-exim` user).
- **Integration role:** Provides the target group metadata that `groupmod` will mutate; likely used to verify how primary-group references are handled.
- **Risks:** If `group`/`gshadow` or `group`/`passwd` drift, test can fail for consistency reasons unrelated to the intended error path.
- **Study notes:** The presence of both `foo` and `Debian-exim` suggests coverage of “normal extra group” and “group tied to a real account primary gid” paths.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion for the `group` fixture.
- **Important symbols/config:** Mirrors group names from `group`; most entries use `*` (no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name-level parity with `group` is required; `groupmod` updates often touch both files.
- **Integration role:** Ensures test runs against realistic dual-file group state, not just `/etc/group`.
- **Risks:** Missing or mismatched entries can trigger parse/sync failures and mask the specific `groupmod` behavior under test.
- **Study notes:** No administrators/members are set (`::`), so test isolates GID/group-record mutation rather than membership edge cases.

### `config/etc/login.defs`
- **Purpose:** Baseline shadow-suite policy/config fixture used by account/group tools during test execution.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, plus standard Debian-like defaults.
- **Dependencies:** Read by shadow utilities to resolve defaults and constraints; interacts indirectly with `groupmod` validation logic.
- **Integration role:** Stabilizes tool behavior so failures are attributable to test scenario, not host defaults.
- **Risks:** If values diverge from test assumptions (e.g., gid ranges), behavior may change from “targeted error” to “range/config error.”
- **Study notes:** Mostly generic; key relevance here is deterministic numeric policy and environment consistency.

### `config/etc/passwd`
- **Purpose:** User account fixture for primary-group linkage checks during `groupmod`.
- **Important symbols/config:** `Debian-exim:x:102:102:...` ties user primary GID to group `102`; no `foo` user exists.
- **Dependencies:** Primary GID fields must match `group` IDs; password-state semantics live in `shadow`.
- **Integration role:** Supplies the record that may need rewrite if a group’s GID changes and that group is a user’s primary group.
- **Risks:** Minimal account set means narrow coverage; malformed gid references would cause unrelated failures.
- **Study notes:** This file is the critical cross-reference proving whether group GID changes propagate (or error) when primary-group users exist.

### `config/etc/shadow`
- **Purpose:** Password aging/lock-state fixture paired with `passwd`.
- **Important symbols/config:** `Debian-exim:!:` indicates a locked password; most system users use `*` (non-login style).
- **Dependencies:** Must match usernames in `passwd`; lock semantics may influence tool behavior and error-path expectations in this test family.
- **Integration role:** Provides account lock context while `groupmod` processes group/primary-gid relationships.
- **Risks:** Username mismatch with `passwd` can invalidate setup; lock markers (`!` vs `*`) can alter code paths if test expects a specific locked-state interpretation.
- **Study notes:** The `Debian-exim` locked entry is likely intentional signal data for the “locked passwd” scenario naming, alongside primary-group coupling via gid `102`.

