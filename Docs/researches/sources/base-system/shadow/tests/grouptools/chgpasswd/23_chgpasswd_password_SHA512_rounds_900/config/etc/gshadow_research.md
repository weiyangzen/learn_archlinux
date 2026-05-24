# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/23_chgpasswd_password_SHA512_rounds_900/config/etc/gshadow

Source group: `group-005720-718918b23f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for the `chgpasswd` test case (`SHA512 rounds 900` scenario).
- **Important symbols/config:** Standard `/etc/group` entries with `name:x:GID:members`; password field is `x` for all groups, indicating password data is expected elsewhere (`/etc/gshadow`).
- **Dependencies:** Must stay aligned with `gshadow` (same group names/order) and with `passwd` primary GIDs for users.
- **Integration role:** Provides canonical group namespace/GIDs that `chgpasswd` and related shadow/group parsers operate on during test execution.
- **Risks:** Any group/GID mismatch with `gshadow` or `passwd` can turn this from a crypto-behavior test into a data-consistency failure.
- **Study notes:** Includes service groups (`www-data`, `Debian-exim`, `crontab`) likely to reflect Debian-like defaults used by upstream tests.

### `config/etc/gshadow`
- **Purpose:** Secure group password/admin/member fixture paired to `group`.
- **Important symbols/config:** `/etc/gshadow` format `group:password:admins:members`; most password fields are `*` (non-usable/locked style), while `crontab` and `Debian-exim` use `x` in-field.
- **Dependencies:** Parsed by shadow group tooling (`chgpasswd` path under `grouptools`), and must correspond one-to-one with `group`.
- **Integration role:** Primary target file for group password hashing behavior (where SHA-512 rounds settings would be reflected after updates).
- **Risks:** Mixed markers (`*` vs `x`) can trigger edge-path behavior; if intentional, good coverage, but fragile if test expectations assume uniform lock markers.
- **Study notes:** This file is the key artifact to inspect before/after test run to confirm hash algorithm/rounds effects.

### `config/etc/passwd`
- **Purpose:** User account fixture to provide realistic UID/GID mappings and system principals.
- **Important symbols/config:** Standard `/etc/passwd` schema; mostly system users with non-login shells, plus `root` and service accounts.
- **Dependencies:** Primary GIDs must exist in `group`; usernames should align with `shadow`.
- **Integration role:** Not the direct crypto target for group password changes, but needed so account/group validation in tooling does not fail.
- **Risks:** Missing user/group cross-links can cause auxiliary validation failures and mask the intended `chgpasswd` behavior under test.
- **Study notes:** Fixture appears intentionally minimal (system-centric accounts only), reducing noise for group-password-focused tests.

### `config/etc/shadow`
- **Purpose:** Secure user password-aging fixture accompanying `passwd`.
- **Important symbols/config:** `root` has an MD5-style hash prefix (`$1$...`), many others are `*` (disabled), `Debian-exim` is `!` (locked). Includes aging fields (`lastchg:min:max:warn`).
- **Dependencies:** Must match usernames from `passwd`; parsed by shadow library/tooling in the test environment.
- **Integration role:** Secondary support fixture; ensures full account database integrity while running group-password tooling tests.
- **Risks:** Legacy MD5 root hash is weak by real-world standards, but likely intentional as static test data; if any test implicitly asserts default hash policy, this could interact with expectations.
- **Study notes:** Presence of varied lock/hash states (`$1$`, `*`, `!`) suggests fixture is designed to exercise parser robustness, not just happy-path authentication.

