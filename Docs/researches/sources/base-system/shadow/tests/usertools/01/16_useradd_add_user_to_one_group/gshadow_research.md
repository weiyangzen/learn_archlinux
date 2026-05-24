# Research: sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group/gshadow

Source group: `group-007298-c571a2e10676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group/group`

- **Purpose:** Expected `/etc/group` state for a `useradd` test where `test1` is added to one supplementary group.
- **Important symbols/config:**
  - `src:x:40:test1` is the key assertion: `test1` appears in exactly one extra group (`src`).
  - `test1:x:1000:` defines the user-private primary group for `test1` (GID 1000) with no listed members.
- **Dependencies:** Must stay consistent with `passwd` (primary GID), and with `gshadow` membership for `src`.
- **Integration role:** Serves as fixture/golden data for group membership verification in shadow’s usertools test suite.
- **Risks:**
  - Group/gshadow divergence can cause false negatives or unclear failures.
  - Hardcoded system groups/GIDs are distro-shaped and may reduce portability.
- **Study notes:** Validate that only `src` contains `test1`; verify no accidental extra supplementary memberships.

## FILE: `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group/gshadow`

- **Purpose:** Expected `/etc/gshadow` companion state for the same group-membership test.
- **Important symbols/config:**
  - `src:*::test1` mirrors supplementary membership from `group`.
  - `test1:!::` indicates locked group password entry for the per-user group.
  - Mixed `*` and `x` password markers appear (`crontab`, `Debian-exim` use `x`), reflecting fixture realism.
- **Dependencies:** Must mirror `group` member lists and group names exactly.
- **Integration role:** Ensures shadow-group security database is updated consistently with visible group database.
- **Risks:**
  - Inconsistent member lists between `group` and `gshadow` can break auth/group tooling.
  - Password marker conventions (`*`, `x`, `!`) may behave differently across environments.
- **Study notes:** Cross-check group names and member columns 1:1 with `group`, especially `src` and `test1`.

## FILE: `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group/passwd`

- **Purpose:** Expected `/etc/passwd` state after creating `test1`.
- **Important symbols/config:**
  - `test1:x:1000:1000::/home/test1:/bin/sh` captures user creation defaults in this test.
  - Primary group linkage is via GID `1000`, expected to map to `group` entry `test1:x:1000:`.
- **Dependencies:** Must align with `group` (primary GID) and `shadow` (same username account entry).
- **Integration role:** Confirms account identity fields (UID/GID/home/shell) independent of supplementary group list mechanics.
- **Risks:**
  - Assumes stable UID/GID allocation (`1000`), which can vary outside controlled test harnesses.
  - Shell/home defaults may differ by build or configuration if test harness is not isolated.
- **Study notes:** Main invariant is identity consistency: same username and numeric IDs across passwd/shadow/group.

## FILE: `sources/base-system/shadow/tests/usertools/01/16_useradd_add_user_to_one_group/shadow`

- **Purpose:** Expected `/etc/shadow` secure account state for the created user.
- **Important symbols/config:**
  - `test1:!:@TODAY@:0:99999:7:::` is the critical line:
    - `!` means password login locked/unset.
    - `@TODAY@` is a dynamic placeholder for last-change day substitution by the test harness.
    - Aging policy fields are set (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** Must match `passwd` usernames and test framework macro replacement for `@TODAY@`.
- **Integration role:** Verifies security-side account initialization and date-sensitive behavior after `useradd`.
- **Risks:**
  - If `@TODAY@` substitution fails, test can fail nondeterministically.
  - Date/epoch handling differences can break expectations across platforms/timezones.
  - Legacy hash style on root entry (`$1$...`) may be irrelevant to this case but can distract during diff review.
- **Study notes:** Focus on `test1` row semantics; treat other rows as baseline context unless the test explicitly asserts them.

