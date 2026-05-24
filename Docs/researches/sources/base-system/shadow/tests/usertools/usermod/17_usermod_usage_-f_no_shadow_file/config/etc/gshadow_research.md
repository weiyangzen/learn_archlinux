# Research: sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config/etc/gshadow

Source group: `group-008079-278547bd06b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `usermod` test case; provides standard system groups and GIDs.
- **Important symbols/configuration**:
  - Classic group format: `name:passwd:GID:members`.
  - Mostly `x` in passwd field (delegated to `gshadow`).
  - Includes many Debian-style system groups (`sudo`, `plugdev`, `nogroup`, `Debian-exim`, etc.).
  - No explicit group with GID `1000` (while `foo` user in `passwd` uses GID `1000`).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Interacts with `passwd` primary group IDs.
- **Integration role**:
  - Supplies group namespace for the test environment around `usermod` behavior.
- **Risks**:
  - `foo` primary GID (`1000`) missing from group DB may trigger edge-path behavior unrelated to target flag.
  - Any drift between `group` and `gshadow` can change failure mode.
- **Study notes**:
  - Verify whether this missing GID is intentional for this specific test or incidental fixture reuse.

---

### `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata.
- **Important symbols/configuration**:
  - Format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no group password).
  - `crontab` and `Debian-exim` use `x` in password field, unlike others.
- **Dependencies**:
  - Group names must match `/etc/group` exactly.
  - Behavior depends on shadow-utils parsing of `*` vs `x` group password markers.
- **Integration role**:
  - Ensures group-shadow file exists so test can isolate `usermod` user-shadow handling from group-shadow handling.
- **Risks**:
  - Non-uniform password markers (`*` vs `x`) may exercise extra parser branches.
  - Name mismatch with `/etc/group` would invalidate test assumptions.
- **Study notes**:
  - Confirm test assertions do not depend on specific group password markers unless explicitly intended.

---

### `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config/etc/passwd`

- **Purpose**: User account fixture for `usermod` test input.
- **Important symbols/configuration**:
  - Standard fields: `login:passwd:UID:GID:GECOS:home:shell`.
  - Contains system accounts plus `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `foo` exists in `passwd` but has no corresponding primary group entry in `/etc/group` (GID `1000` absent).
- **Dependencies**:
  - Should pair with `/etc/shadow` for password-aging operations.
  - `usermod -f` target relevance likely tied to per-user shadow entry availability.
- **Integration role**:
  - Provides candidate non-system user (`foo`) likely used by the test case.
- **Risks**:
  - `foo` lacking a matching group can introduce secondary validation errors.
  - Shell/home choices (`/nonexistent`, `/bin/sh`) may affect unrelated checks if test script does extra account validation.
- **Study notes**:
  - Cross-check test harness for which user is passed to `usermod`; `foo` appears designed as the mutable test subject.

---

### `sources/base-system/shadow/tests/usertools/usermod/17_usermod_usage_-f_no_shadow_file/config/etc/shadow`

- **Purpose**: Password/aging fixture used to test `usermod` options that require shadow data (`-f` inactive days logic).
- **Important symbols/configuration**:
  - Standard shadow fields: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - System users mostly `*` (locked), `Debian-exim` is `!` (locked), `root` has real hash.
  - **No `foo` entry** despite `foo` being present in `passwd`.
- **Dependencies**:
  - Must align with `/etc/passwd` usernames for normal operation; this fixture intentionally violates that for at least one user.
- **Integration role**:
  - Central to this scenario: simulates missing shadow record (and/or missing shadow-state path) while `passwd` user exists, which is directly relevant to `usermod -f` usage/error handling.
- **Risks**:
  - Missing `foo` shadow row can alter code path from “set inactivity” to “no shadow info/usage error.”
  - Historical day values are old/static; if test compares exact rewritten values, date-dependent behavior could matter.
- **Study notes**:
  - Key invariant for this work item is the passwd/shadow mismatch for `foo`; inspect the matching test script/assertions to confirm expected diagnostic/exit code.

