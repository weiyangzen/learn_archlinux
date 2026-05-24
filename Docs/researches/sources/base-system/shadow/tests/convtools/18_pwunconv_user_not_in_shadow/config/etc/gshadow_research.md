# Research: sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config/etc/gshadow

Source group: `group-005079-0f3aa3b0af8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in a `pwunconv` edge case where user `foo` exists in account/group data but not in `/etc/shadow`.
- **Important symbols/config**:
  - Most groups use `x` in password field (expects secret in `/etc/gshadow`).
  - `users:x:100:foo` makes `foo` a supplemental member of `users`.
  - `foo:$1$foogroupPassword:1000:` defines a private group for GID `1000` with an inline MD5-crypt hash in `/etc/group` (non-`x`).
- **Dependencies**: Must align with `/etc/passwd` GIDs and `/etc/gshadow` group names; here alignment is intentionally incomplete for `foo`.
- **Integration role**: Supplies group-side inconsistency for conversion tools (`convtools`), especially group/shadow split handling.
- **Risks**:
  - Inline hashed group password bypasses normal `gshadow` separation model.
  - Missing corresponding `foo` entry in `/etc/gshadow` can trigger mismatch paths.
- **Study notes**: Track whether test expects preservation, normalization, or warning for the `foo` group password location.

### `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture.
- **Important symbols/config**:
  - Most entries are `*` (locked/no valid group password).
  - `crontab:x::` and `Debian-exim:x::` use `x`, indicating password indirection semantics.
  - No `foo` entry exists despite `foo` group existing in `/etc/group`.
- **Dependencies**: Cross-checked against `/etc/group` names; omissions are the key anomaly in this test.
- **Integration role**: Forces conversion logic to handle missing secure-group record for an existing group.
- **Risks**:
  - Group DB divergence may expose fragile assumptions in tools that expect 1:1 `group`↔`gshadow`.
- **Study notes**: Verify if harness validates warnings/errors for missing `gshadow` entries or silently tolerates them.

### `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config/etc/passwd`
- **Purpose**: Primary account database fixture before/for `pwunconv`.
- **Important symbols/config**:
  - Normal system accounts with `x` in password field (shadow-backed).
  - `foo:x:1000:1000:::/bin/false` exists with UID/GID `1000`, password placeholder `x`.
  - `foo`’s primary GID (`1000`) matches group `foo` in `/etc/group`.
- **Dependencies**: Relies on `/etc/shadow` for actual password hashes when password field is `x`.
- **Integration role**: Creates the central inconsistency: account `foo` requires shadow entry, but shadow file lacks it.
- **Risks**:
  - `pwunconv` may fail, skip, or emit invalid passwd output when shadow row is missing.
  - Authentication semantics for `foo` are undefined without a shadow secret source.
- **Study notes**: Key assertion target is likely behavior for this missing-shadow-user edge case (error handling vs fallback).

### `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/config/etc/shadow`
- **Purpose**: Secure password database fixture intentionally missing one user (`foo`).
- **Important symbols/config**:
  - Contains entries for standard users (`root`, daemon accounts, etc.) with aging fields.
  - Password markers include real hash (`root`), `*` (locked/non-login), and `!` (`Debian-exim` locked).
  - No `foo` line exists despite `foo:x` in `/etc/passwd`.
- **Dependencies**: Must correspond to `/etc/passwd` usernames for shadow-backed accounts; this file deliberately breaks that for `foo`.
- **Integration role**: Drives the named test scenario (`user_not_in_shadow`) for conversion robustness.
- **Risks**:
  - Incomplete passwd↔shadow mapping can cause data loss or malformed merge during `pwunconv`.
  - Tool behavior may differ by strictness (hard fail vs partial conversion).
- **Study notes**: Confirm expected outcome in test assertions: whether missing entries are reported, auto-handled, or block conversion.

