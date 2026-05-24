# Research: sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/gshadow

Source group: `group-007962-f8e429637987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/group`

- **Purpose**
  - Baseline `/etc/group` fixture for test `67_useradd_locked_gshadow`, defining system groups and memberships before `useradd` runs.
- **Important symbols/config**
  - Format: `group_name:password_placeholder:GID:member_list`.
  - Most entries use `x` in password field (expecting secure group data in `gshadow`).
  - Notable mappings: `root` group `0`, `users` group `100`, `nogroup` `65534`.
  - Pre-seeded member links (e.g., `sys`/`adm`/`lp` include `root`) provide consistency checks against `gshadow`.
- **Dependencies**
  - Must stay aligned with paired `config/etc/gshadow` entries (same group names/order/ownership intent).
  - Interacts with `passwd` primary GIDs to ensure user↔group resolution is valid.
- **Integration role**
  - Serves as authoritative non-secret group database input for the shadow test harness.
  - Likely used to verify `useradd` behavior when group security state is controlled via locked/active `gshadow` entries.
- **Risks**
  - Drift vs `gshadow` (missing group, mismatched members) can cause false test failures unrelated to `useradd`.
  - Legacy distro-specific IDs/names may reduce portability if reused outside this fixture context.
- **Study notes**
  - Compare each group row with same-name row in `gshadow`; this test family is sensitive to split-database consistency.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/gshadow`

- **Purpose**
  - Secure group database fixture paired with `group`, explicitly modeling locked vs non-locked group-password states.
- **Important symbols/config**
  - Format: `group_name:encrypted_or_state:admins:members`.
  - Most groups use `*` (locked/unusable group password).
  - Two exceptions use `x`: `crontab` and `Debian-exim`, which is the key signal in this fixture.
  - Mirrors membership/admin data from `group` for entries that include members (e.g., `sys`, `adm`, `lp` with `root`).
- **Dependencies**
  - Tight one-to-one dependency on `config/etc/group`.
  - Consumed by shadow tools (`useradd`/group logic) that honor `gshadow` over legacy group-password field.
- **Integration role**
  - Central to this test case’s scenario: locked group-password environment with selective alternate markers.
  - Lets the test assert behavior when `gshadow` is present and mostly non-authenticating.
- **Risks**
  - Using `x` in `gshadow` password field is unusual in many setups; behavior may vary if tool logic assumes hash/lock tokens only.
  - Any missing mirrored entry relative to `group` can break parsing or test expectations.
- **Study notes**
  - Focus on why only `crontab` and `Debian-exim` differ from `*`; that likely encodes the edge condition under test.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/passwd`

- **Purpose**
  - Baseline `/etc/passwd` account fixture defining users, UID/GID bindings, homes, and shells.
- **Important symbols/config**
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - System/service accounts dominate; `root` uses `/bin/bash`, many service users use `/bin/sh`, `Debian-exim` uses `/bin/false`.
  - `x` placeholder indicates real credential state is in `/etc/shadow`.
  - Primary GIDs tie into `group` (e.g., `www-data` 33, `nobody` 65534).
- **Dependencies**
  - Requires matching credential rows in `config/etc/shadow`.
  - Requires corresponding groups in `config/etc/group` for each primary GID.
- **Integration role**
  - Provides identity namespace onto which `useradd` adds/validates new entries during test execution.
- **Risks**
  - UID/GID mismatch against group file can invalidate user creation assertions.
  - Service-style shells/homes can affect secondary checks if test logic accidentally assumes login-capable users.
- **Study notes**
  - Verify any created user does not collide with existing UID/GID range implied by this fixture.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/shadow`

- **Purpose**
  - Secure password-aging fixture paired with `passwd`, establishing lock states and aging defaults.
- **Important symbols/config**
  - Format: `user:password_hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`); many system users use `*` (non-login).
  - `Debian-exim` uses `!` (explicitly locked account).
  - Aging fields are mostly uniform: `min=0`, `max=99999`, `warn=7`.
- **Dependencies**
  - One-to-one user dependency with `config/etc/passwd`.
  - Shadow semantics are interpreted by shadow-utils during `useradd`/account policy handling.
- **Integration role**
  - Defines account lock/credential baseline so test behavior is driven by controlled auth states, not host defaults.
- **Risks**
  - Historic hash format (`$1$` MD5) may trigger policy/tooling warnings in stricter environments.
  - Inconsistent lock markers (`*` vs `!`) carry different semantics; misuse can alter expected auth behavior.
- **Study notes**
  - Distinguish account-level locking here (`shadow`) from group-level locking in `gshadow`; this test appears to exercise both layers indirectly.

