# Research: sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config/etc/gshadow

Source group: `group-005997-3bd6d0b65c0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config/etc/group`
- **Purpose**: Baseline group database fixture for test case `67_gpasswd-A_myuser`.
- **Important symbols/config**:
  - `foo:x:1000:` is the target non-system group (likely the one `gpasswd` operates on).
  - Standard system groups are present to make the fixture realistic.
  - No explicit member list for `foo` (empty 4th field).
- **Dependencies**:
  - Must stay consistent with `gshadow` entry for same group names.
  - GID `1000` links to users in `passwd` (notably `foo` and `myuser`).
- **Integration role**: Input state for group resolution and write-back behavior when `gpasswd -A` updates admin metadata (typically in `gshadow`, not `group`).
- **Risks**:
  - Mismatch with `gshadow` names/order can cause test failures unrelated to target behavior.
  - Empty member list can be misread as “no association,” though primary-group linkage may still exist via `passwd`.
- **Study notes**: In shadow-utils tests, `group` often remains unchanged for admin updates; check diffs against `gshadow` after command execution.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture used by `gpasswd`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - `foo:*::` starts with no admins and no members.
  - Most system groups use `*` (locked/no usable group password); some use `x`.
- **Dependencies**:
  - Group names must align 1:1 with `/etc/group`.
  - `-A myuser` requires `myuser` to exist in `/etc/passwd`.
- **Integration role**: Primary expected mutation point for this test; `gpasswd -A myuser foo` should populate the **admins** field for `foo`.
- **Risks**:
  - Confusion between admins field (3rd) and members field (4th) can produce incorrect assertions.
  - If test harness normalizes line order/format differently, strict text comparisons may fail.
- **Study notes**: For this scenario, validate exact post-state of `foo` entry (likely `foo:*:myuser:`) rather than broad file-wide differences.

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config/etc/passwd`
- **Purpose**: User account fixture providing principals referenced by group tools.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false`
  - `myuser:x:1001:1000:::/bin/bash`
  - `myuser` exists and has primary GID `1000` (group `foo`).
- **Dependencies**:
  - UID/GID mapping must match `group`.
  - `shadow` must include corresponding password entries for all users.
- **Integration role**: Supplies identity lookup for `gpasswd -A myuser`; confirms admin target user is valid.
- **Risks**:
  - `myuser` not listed in `group` members may appear inconsistent, but primary group membership via GID is valid.
  - Duplicate/incorrect GIDs would invalidate intended test semantics.
- **Study notes**: This fixture intentionally separates “primary group membership” (`passwd`) from “supplementary list membership” (`group`/`gshadow`).

### `sources/base-system/shadow/tests/grouptools/gpasswd/67_gpasswd-A_myuser/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture complementing `passwd`.
- **Important symbols/config**:
  - `myuser::12977:0:99999:7:::` has empty password field.
  - Service/system accounts mostly locked (`*`/`!`), matching typical testbed hygiene.
- **Dependencies**:
  - Username set must match `passwd`.
  - Not directly tied to group admin fields but required for consistent account DB state.
- **Integration role**: Ensures user database completeness so group-tool tests run in a realistic NSS/auth context.
- **Risks**:
  - Empty password for `myuser` may affect unrelated auth-path tests if reused outside this case.
  - Aging fields are legacy-style day counts; portability assumptions could matter in strict parsers.
- **Study notes**: For `gpasswd -A` behavior, `shadow` is mostly background context; focus assertions on `gshadow` admin field changes.

