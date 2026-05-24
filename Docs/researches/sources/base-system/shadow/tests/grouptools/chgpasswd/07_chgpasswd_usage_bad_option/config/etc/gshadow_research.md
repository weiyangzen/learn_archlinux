# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/gshadow

Source group: `group-005676-ce48d590bc63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chgpasswd` bad-option usage test case; provides a realistic baseline group database.
- **Important symbols/configuration**: Standard colon format `name:x:GID:members`. Mostly empty member lists. Includes privileged/system groups (`root`, `sudo`, `shadow`) plus regular/service groups (`users`, `www-data`, `Debian-exim`).
- **Dependencies**: Must stay structurally aligned with fixture `gshadow` (same group names expected) and broadly consistent with primary GIDs in `passwd`.
- **Integration role**: Acts as authoritative group map that the test harness exposes to `chgpasswd`; for a usage-error path, this file should remain unchanged.
- **Risks**: Drift vs `gshadow` or `passwd` can cause failures unrelated to option parsing. Manual edits can accidentally introduce semantic test changes.
- **Study notes**: Good control sample for checking “no mutation on CLI misuse” behavior by diffing pre/post fixture state.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture to validate shadow-group handling context during `chgpasswd` invocation.
- **Important symbols/configuration**: Format `group:passwd:admins:members`. Most entries use `*` (locked/no usable password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Requires name parity with `group`; consumed by shadow-utils group-management code paths.
- **Integration role**: Ensures the test environment includes both public and shadow group stores, matching real system expectations.
- **Risks**: Any mismatch with `group` can trigger consistency/lookup errors and mask the target “bad option usage” behavior.
- **Study notes**: The mixed `*`/`x` values are useful for verifying parser tolerance of varied but valid shadow-group password markers.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture supplying user-to-UID/GID mappings for the test environment.
- **Important symbols/configuration**: Standard entries for core/system accounts; `Debian-exim` shell is `/bin/false`; includes `nobody` with UID/GID `65534`.
- **Dependencies**: Primary GIDs should map to entries in `group`; username set should align with `shadow`.
- **Integration role**: Provides account context so group/password tools run against a realistic NSS-style local file set.
- **Risks**: Inconsistent UID/GID relationships or missing users vs `shadow` can cause setup/lookup failures unrelated to the option-error path.
- **Study notes**: Service-heavy account mix mirrors Debian-like defaults, reducing risk that test behavior is an artifact of an overly minimal fixture.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture for password-aging/auth metadata in the test sandbox.
- **Important symbols/configuration**: Root has a real hash (`$1$...`, MD5-crypt style). Most system users are `*` (disabled), `Debian-exim` is `!` (locked). Aging fields are populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**: Username parity with `passwd`; parsed by shadow-utils during account/password operations.
- **Integration role**: Completes the canonical local auth database set so `chgpasswd` runs in a lifelike environment even when expected to exit on invalid options.
- **Risks**: Real hash material in fixtures may be sensitive in some contexts; legacy hash type could affect policy-sensitive environments if reused outside tests.
- **Study notes**: Presence of diverse lock/hash states (`$1$`, `*`, `!`) is valuable for ensuring the negative-path test is isolated from credential-state corner cases.

