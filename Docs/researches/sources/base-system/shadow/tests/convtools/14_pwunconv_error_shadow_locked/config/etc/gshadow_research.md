# Research: sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config/etc/gshadow

Source group: `group-005068-90d52ecd5da1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in a `shadow` convtools scenario; provides baseline group DB plus intentionally unusual entries.
- **Important symbols/configuration**:
  - Standard system groups with `x` in password field (expecting real group secrets in `gshadow`).
  - `users:x:100:foo` includes member `foo`.
  - `foo:$1$foogroupPassword:1000:` defines a nonstandard group-password hash directly in `/etc/group` (not `x`), and GID `1000`.
- **Dependencies**:
  - Must be cross-checked with `gshadow` for group password/admin/member consistency.
  - Must align with `passwd` for member existence (`foo` is referenced here).
- **Integration role**: Feeds conversion/account tools (`pwunconv` test path) that reconcile visible vs shadowed account/group data.
- **Risks/edge conditions**:
  - `foo` group exists here but not in `gshadow`.
  - `foo` user is referenced as member but absent from `passwd`.
  - Hash in `/etc/group` can trigger conversion/error paths.
- **Study notes**: This file appears crafted to provoke mismatch handling rather than represent a clean system state.

### `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config/etc/gshadow`
- **Purpose**: Companion shadow group database fixture for the same test case.
- **Important symbols/configuration**:
  - Most entries are `*` (group password disabled/locked style).
  - `crontab:x::` and `Debian-exim:x::` use `x` rather than `*`, atypical versus surrounding entries.
  - No `foo` entry, despite `foo` existing in `/etc/group`.
- **Dependencies**:
  - Strongly coupled to `/etc/group`; entry set should normally match.
  - Parsed by shadow/group conversion utilities for password/admin/member migration behavior.
- **Integration role**: Supplies the “shadowed” group side needed to test conversion logic under inconsistent data.
- **Risks/edge conditions**:
  - Missing `foo` gshadow row can force error or repair logic.
  - Mixed `*`/`x` markers may exercise code paths for marker interpretation.
- **Study notes**: Key inconsistency with `/etc/group` is likely intentional test stimulus.

### `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config/etc/passwd`
- **Purpose**: Base public user database fixture for the scenario.
- **Important symbols/configuration**:
  - Standard system/service accounts only; no regular `foo` user account.
  - Password field is `x` for all listed users, indicating secrets expected in `/etc/shadow`.
  - `Debian-exim` shell is `/bin/false` (service account behavior).
- **Dependencies**:
  - Must align with `/etc/shadow` by username.
  - Group references (primary GID) should exist in `/etc/group`.
- **Integration role**: One side of passwd/shadow pair used by `pwunconv`-related logic.
- **Risks/edge conditions**:
  - `foo` appears in group membership but not here, creating cross-file identity inconsistency.
- **Study notes**: Cleanly “shadowed” passwd format, but deliberately incomplete relative to group membership.

### `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/config/etc/shadow`
- **Purpose**: Shadow password database fixture paired with `passwd` for conversion/error-path testing.
- **Important symbols/configuration**:
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
  - Most system accounts use `*` (non-login/locked password semantics).
  - `Debian-exim:!:` explicitly locked marker differs from `*`.
  - Aging fields are populated in classic shadow format.
- **Dependencies**:
  - Username set should map to `/etc/passwd`.
  - Read/transform behavior depends on how tools interpret `*` vs `!`.
- **Integration role**: Drives password-source behavior during `pwunconv`/shadow handling in this test directory.
- **Risks/edge conditions**:
  - Mixed lock markers (`*` and `!`) may intentionally trigger nuanced handling.
  - Presence of real hash for root alongside locked service users tests mixed-state processing.
- **Study notes**: The fixture is structured to exercise lock-state interpretation and failure handling, not a fully normalized deployment snapshot.

