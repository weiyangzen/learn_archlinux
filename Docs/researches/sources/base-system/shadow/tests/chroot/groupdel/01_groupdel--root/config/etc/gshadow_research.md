# Research: sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config/etc/gshadow

Source group: `group-004695-a7306fddb47b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for `shadow` chroot test `groupdel/01_groupdel--root`; provides the target state that `groupdel --root` operates on.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `bin`, …) plus Debian-style service groups (`www-data`, `Debian-exim`).
  - Distinct GIDs like `crontab:101` and `Debian-exim:102` likely act as explicit deletion/non-deletion test candidates.
  - All member lists are empty (`...:` at end), so fixture isolates group existence/GID logic from supplementary membership complexity.
- **Dependencies**:
  - Must stay aligned with `gshadow` group names.
  - GIDs are referenced by primary GID fields in `passwd`.
- **Integration role**: Input file mounted under test chroot root; `groupdel` mutates this file and test assertions likely diff against expected post-state.
- **Risks**:
  - Empty member lists reduce coverage of behavior when users are supplementary group members.
  - Debian-specific set can make assumptions less portable to non-Debian defaults.
- **Study notes**: Track which groups are referenced as primary GID in `passwd` before deletion tests; those should trigger safety checks.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion fixture for the same `groupdel --root` test.
- **Important symbols/config**:
  - One entry per group in `group`.
  - Most entries use `*` (no usable group password), while `crontab`/`Debian-exim` use `x`, giving slight variation in password-field state.
  - Admin/member fields are empty (`::`), matching the simplified fixture style.
- **Dependencies**:
  - Name parity with `group` is critical; deletion should remove from both files.
  - Parsed by shadow-utils routines that coordinate `group` + `gshadow` writes.
- **Integration role**: Verifies that `groupdel` updates secure metadata consistently under chroot, not just `/etc/group`.
- **Risks**:
  - Minimal admin/member data means little coverage for edge cases involving gshadow admins/members.
- **Study notes**: In this test family, mismatches between `group` and `gshadow` would likely be interpreted as fixture corruption, not command behavior.

### `config/etc/passwd`
- **Purpose**: User account fixture used to validate whether target groups are in use as users’ primary groups during deletion.
- **Important symbols/config**:
  - Primary GID mapping examples: `games -> 60`, `man -> 12`, `Debian-exim -> 102`, `nobody/sync -> 65534`.
  - System accounts use non-login shells (`/bin/sh` for many service users, `/bin/false` for `Debian-exim`).
  - No supplementary-group data here (that would be elsewhere), keeping focus on primary-group constraints.
- **Dependencies**:
  - GID values must exist in `group` for consistency.
  - Username set is mirrored in `shadow`.
- **Integration role**: Supplies guard-condition data for `groupdel` (cannot delete group if still primary for a user, depending on tool policy and options).
- **Risks**:
  - Limited user population may miss corner cases (duplicate GID use patterns, unusual shells/home setups).
- **Study notes**: When interpreting test outcomes, check whether the deleted group is referenced in the 4th field (primary GID) here.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`; mostly present to keep account DB complete and valid inside chroot.
- **Important symbols/config**:
  - `root` has a real hash; most system accounts are locked with `*`; `Debian-exim` uses `!`.
  - Common aging fields (`12977/12991`, `0:99999:7`) simulate a realistic legacy snapshot.
- **Dependencies**:
  - Username parity with `passwd` is required.
  - Used by account-management library code paths even if group deletion is the main operation.
- **Integration role**: Prevents unrelated account-db validation failures while running `groupdel --root` against fixture `/etc`.
- **Risks**:
  - Old-style hash/aging values may be historically realistic but not representative of modern hardened defaults.
- **Study notes**: For this specific work item, `shadow` is mostly environmental scaffolding; direct `groupdel` logic relevance is low compared with `group`/`gshadow`/`passwd`.

