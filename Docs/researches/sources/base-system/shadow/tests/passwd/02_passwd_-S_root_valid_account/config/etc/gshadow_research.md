# Research: sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/config/etc/gshadow

Source group: `group-006839-f2d575f113aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/config/etc/group`

- **Purpose**: Group database fixture for the `passwd -S root` valid-account test case.
- **Important symbols/configuration**:
  - Canonical system groups (`root`, `daemon`, `sudo`, `users`, etc.) with stable GIDs.
  - `foo:x:1000:` provides a non-system user group for cross-file consistency checks.
  - Uses `x` in password field, implying group secrets live in `gshadow`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Parsed by libc/NSS and shadow-utils tooling during test execution.
- **Integration role**:
  - Supplies group-name/GID resolution so account status output is evaluated in a realistic base-system context.
- **Risks**:
  - Any GID/name mismatch versus `passwd`/`gshadow` can cause unrelated lookup failures and hide the `passwd -S` behavior under test.
- **Study notes**:
  - Verify whether the test asserts only root status or also depends on full account DB parse success.

### `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/config/etc/gshadow`

- **Purpose**: Secure group database counterpart to `group` for the same fixture.
- **Important symbols/configuration**:
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating delegated/placeholder password handling style.
  - Includes `foo:*::` matching custom group in `group`.
- **Dependencies**:
  - Group names must mirror `group` exactly.
  - Consumed by shadow-aware group tools; consistency prevents parse/path errors in test setup.
- **Integration role**:
  - Completes expected `/etc` security metadata so environment resembles a real shadow-enabled system.
- **Risks**:
  - Divergence from `group` (missing/extra groups) may trigger warnings or failures unrelated to root account status.
- **Study notes**:
  - Check if this specific test invokes only `passwd -S` or also validates ancillary integrity checks that read `gshadow`.

### `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/config/etc/passwd`

- **Purpose**: Primary account database fixture used when querying root status.
- **Important symbols/configuration**:
  - `root:x:0:0:root:/root:/bin/bash` is the focal account (UID/GID 0, shell enabled).
  - Standard service/system users are present to mimic Debian-like baseline.
  - `foo:x:1000:1000:::/bin/false` adds a regular non-login user.
- **Dependencies**:
  - `x` requires corresponding password records in `shadow`.
  - GIDs should resolve via `group`.
- **Integration role**:
  - Provides account identity fields that `passwd -S` uses with shadow data to report status.
- **Risks**:
  - Inconsistency with `shadow` usernames or missing root entry would invalidate the test objective.
  - Service-account shells (`/bin/false`, `/bin/sh`) are realistic but could affect unrelated tests if reused.
- **Study notes**:
  - Confirm this case isolates root validity from other account policies (expired/locked states).

### `sources/base-system/shadow/tests/passwd/02_passwd_-S_root_valid_account/config/etc/shadow`

- **Purpose**: Password-aging and lock-state fixture; critical source for `passwd -S` output classification.
- **Important symbols/configuration**:
  - `root:$1$...:12991:0:99999:7:::` has a real hash and normal aging fields, indicating a valid passworded account.
  - Most system users use `*` (non-login/no password).
  - `Debian-exim:!` is explicitly locked.
  - `foo:$1$...` has a valid hash for non-root reference.
- **Dependencies**:
  - Usernames must align with `passwd`.
  - Parsed by shadow-utils; hash format `$1$` (MD5-crypt) is legacy but valid for fixture behavior.
- **Integration role**:
  - Determines whether root is reported as usable/valid in `passwd -S root`.
- **Risks**:
  - Aging fields (`lastchg`, min/max/warn) can change expected `-S` textual output if test checks full line formatting.
  - Legacy hash algorithm may be disabled in hardened builds, potentially affecting portability.
- **Study notes**:
  - If this test is flaky across environments, first inspect crypto policy compatibility and whether assertions depend on exact status string/date rendering.

