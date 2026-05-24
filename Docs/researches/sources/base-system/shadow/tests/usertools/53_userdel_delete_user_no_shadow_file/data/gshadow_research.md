# Research: sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/data/gshadow

Source group: `group-007521-81e24d27b7ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/data/group`

**Purpose**
- Fixture for `/etc/group` state in a `userdel` test case (`delete_user_no_shadow_file` by directory name).
- Establishes baseline groups before deletion logic runs.

**Important symbols / configuration**
- Standard system groups plus `foo2:x:1001:`.
- `foo2` group GID `1001` aligns with the test user’s likely primary group.
- No explicit member lists (`group` 4th field mostly empty), so membership is primarily via primary GID mapping from `passwd`.

**Dependencies**
- Consumed by shadow test harness and `userdel` group-file parsing/update logic.
- Coupled with `passwd` and `gshadow` fixtures for consistency checks.

**Integration role**
- Input data used to validate whether deleting `foo2` user also updates/removes related group entries as expected by test assertions.

**Risks**
- Numeric IDs and Debian-like baseline groups are distro-shaped; portability assumptions can break if tests expect exact system group sets.
- Empty supplementary membership fields can hide edge cases around multi-group user cleanup.

**Study notes**
- Verify whether expected outputs remove only user references vs deleting `foo2` group entry entirely.
- Check test script assertions for group retention/deletion policy.

---

### FILE: `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/data/gshadow`

**Purpose**
- Fixture for `/etc/gshadow` companion data during the same `userdel` scenario.

**Important symbols / configuration**
- Mirrors `group` names, with locked passwords (`*`) for most entries.
- `crontab` and `Debian-exim` use `x` in password field; `foo2:*::` exists.
- Admin/member fields are empty across entries (`::`), minimizing supplementary complexity.

**Dependencies**
- Parsed by group-shadow handling paths in shadow utilities.
- Must stay structurally synchronized with `group` fixture.

**Integration role**
- Allows test to validate behavior when user is deleted and group metadata exists in `gshadow`, while the test name indicates no `shadow` user-password file.

**Risks**
- Inconsistency between `group` and `gshadow` entry sets would produce failures unrelated to `userdel` behavior.
- Sparse admin/member fields mean limited coverage for member-list pruning logic.

**Study notes**
- Confirm whether test expects `foo2` line deletion in both `group` and `gshadow`.
- Check if missing `/etc/shadow` should bypass only user password handling, not group-shadow updates.

---

### FILE: `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/data/passwd`

**Purpose**
- Fixture for `/etc/passwd` baseline including target user `foo2`.

**Important symbols / configuration**
- Target account: `foo2:x:1001:1001:::/bin/false`.
- Primary group linkage via GID `1001` (matches `group` file’s `foo2` group).
- System/service users present (`root`, `daemon`, `www-data`, `Debian-exim`, etc.) for realistic file context.

**Dependencies**
- Core input to `userdel` account lookup and deletion logic.
- Cross-file consistency expected with `group`/`gshadow` via UID/GID naming conventions.

**Integration role**
- Primary user record source to test deletion when shadow-password file is absent (per case name).
- Lets harness verify account removal without relying on `/etc/shadow` entry processing.

**Risks**
- `foo2` has empty gecos/home fields; if code path assumes non-empty home, behavior may differ from real users.
- Presence of many system users can mask parsing issues if tests only assert target-line removal.

**Study notes**
- Inspect expected post-state files to determine if primary group cleanup is part of this specific test or separately covered.
- Confirm whether failure mode under missing shadow file is “graceful delete” vs “delete with warning.”

