# Research: sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/data/gshadow

Source group: `group-007517-772a50ea5679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/data/group`
- **Purpose:** `/etc/group` fixture for a `userdel` edge-case test (`delete_user_no_shadow_entry`).
- **Important symbols/config:**
  - Standard system groups plus `foo2:x:1001:`.
  - `foo2` group GID `1001` matches target user namespace in `passwd`.
  - No explicit group members listed in any group entry (empty member lists).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Input state before running `userdel`; expected to validate how group records are handled when deleting `foo2`.
- **Risks:** If `foo2` group is intended to be removed/retained, test expectations can become ambiguous without explicit post-state assertions.
- **Study notes:** Check companion test driver/expected files for whether `foo2` group line should persist after user deletion.

### `sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/data/gshadow`
- **Purpose:** `/etc/gshadow` fixture paired with `group` for the same test scenario.
- **Important symbols/config:**
  - Mirrors group names from `group`, including `foo2:*::`.
  - Most entries use `*` in password field; `crontab` and `Debian-exim` use `x`.
  - Empty admin/member fields across entries.
- **Dependencies:** Name-level parity with `group` is required for shadow-utils group database handling.
- **Integration role:** Ensures `userdel` behavior is validated against both group databases, not only `group`.
- **Risks:** Mixed password markers (`*` vs `x`) may be intentional baseline noise; accidental normalization by tooling could break fixture fidelity.
- **Study notes:** Verify whether test asserts updates to both `group` and `gshadow` when `foo2` is deleted and when shadow-user data is missing.

### `sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry/data/passwd`
- **Purpose:** `/etc/passwd` fixture defining the deletable account (`foo2`) and baseline system users.
- **Important symbols/config:**
  - Target entry: `foo2:x:1001:1001:::/bin/false`.
  - `foo2` has UID/GID `1001`, empty GECOS and home fields, non-login shell.
  - System account set resembles Debian-style defaults; includes `nobody` and service users.
- **Dependencies:** `foo2` UID/GID mapping must align with `group`/`gshadow` `foo2` group.
- **Integration role:** Primary deletion target for `userdel`; this file likely changes even if `/etc/shadow` lacks `foo2`.
- **Risks:** Empty home field for `foo2` can affect code paths that compute home removal behavior.
- **Study notes:** Given the test name, confirm whether missing `foo2` in shadow database is the only fault injected, and whether deletion is expected to succeed with warning vs hard failure.

