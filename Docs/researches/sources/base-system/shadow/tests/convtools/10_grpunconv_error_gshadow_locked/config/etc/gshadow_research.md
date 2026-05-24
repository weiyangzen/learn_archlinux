# Research: sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config/etc/gshadow

Source group: `group-005056-8936ff51323d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config/etc/group`
- **Purpose**: Test fixture for group database state during `grpunconv` error handling (`gshadow`-locked scenario by directory name).
- **Important symbols/config**:
  - Standard system groups with `x` in password field (shadowed-style marker).
  - `users:x:100:foo` references member `foo`.
  - `foo:$1$foogroupPassword:1000:` stores an MD5-crypt group password directly in `/etc/group` (non-shadow style).
- **Dependencies**: Parsed together with `/etc/gshadow`; member names should normally align with `/etc/passwd`.
- **Integration role**: Provides intentionally mixed/possibly inconsistent source state to exercise conversion failure paths.
- **Risks**:
  - `foo` user is not present in provided `passwd` fixture (dangling membership).
  - Password hash in `/etc/group` is legacy/insecure style and unusual in modern setups.
  - `foo` group exists here but not in `gshadow`, creating cross-file inconsistency.
- **Study notes**: This file looks crafted to stress reconciliation logic between shadowed and unshadowed group representations, not to model a clean system.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for the same conversion/error test.
- **Important symbols/config**:
  - Most groups use `*` in gshadow password field (locked/unusable group password semantics).
  - `crontab:x::` and `Debian-exim:x::` deviate from `*`.
  - No `foo` entry despite `foo` existing in `/etc/group`.
- **Dependencies**: Must be interpreted with `/etc/group`; conversion tooling expects matching group-name coverage.
- **Integration role**: Likely triggers/validates error behavior when `grpunconv` encounters locked or mismatched `gshadow` state.
- **Risks**:
  - Missing `foo` entry can break strict one-to-one assumptions.
  - Mixed `*`/`x` markers may exercise edge-case branches in password-field handling.
- **Study notes**: The absence of `foo` is probably deliberate to test robustness under partial `gshadow` data.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config/etc/passwd`
- **Purpose**: Account database fixture anchoring valid users/groups for conversion tests.
- **Important symbols/config**:
  - Standard system accounts only; no `foo` user.
  - `Debian-exim` shell is `/bin/false` (service account behavior).
- **Dependencies**: Used with `/etc/group` for membership validation and with `/etc/shadow` for password-aging consistency.
- **Integration role**: Baseline identity set to expose group-member references that do not resolve (`users` group includes `foo`).
- **Risks**:
  - Dangling group member (`foo`) may trigger warnings/errors depending on strictness.
- **Study notes**: Minimal account set appears intentional to isolate group-conversion behavior rather than user-management logic.

## FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/config/etc/shadow`
- **Purpose**: Password-aging fixture paired with `passwd`.
- **Important symbols/config**:
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (disabled logins), `Debian-exim` uses `!`.
  - Uniform aging fields (`0:99999:7`) for most accounts.
- **Dependencies**: Name alignment with `/etc/passwd` is complete in this fixture.
- **Integration role**: Provides realistic shadow state while group conversion tests run; mostly orthogonal to `grpunconv` but needed for full `/etc` fixture completeness.
- **Risks**:
  - Legacy hash format present (test-only concern).
- **Study notes**: This file is comparatively consistent; the main instability in this work item is between `group` and `gshadow`, not `passwd`/`shadow`.

