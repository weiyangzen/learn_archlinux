# Research: sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/gshadow

Source group: `group-006563-e1bafa658c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/group`
- **Purpose**: Static group database fixture for a `shadow` test case named `15_lastlog_bad_option`; likely used to provide deterministic NSS/account context while validating bad CLI option handling in `lastlog`.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - System groups span low GIDs (`0`–`102`) plus `nogroup` at `65534`.
  - `crontab` and `Debian-exim` entries align with Debian-like baseline fixtures.
- **Dependencies**:
  - Must stay UID/GID-consistent with [`.../passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/passwd ).
  - Group names should match [`.../gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/gshadow ).
- **Integration role**: Provides group resolution for test binaries/scripts run in this isolated config root.
- **Risks**:
  - Missing or mismatched GIDs can cause test noise unrelated to option parsing.
  - Empty member lists may hide supplementary-group behavior (acceptable here if test scope is option validation).
- **Study notes**: Good example of minimal-but-realistic group corpus for CLI negative-path tests.

### `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/gshadow`
- **Purpose**: Secure group metadata companion fixture for `/etc/group`.
- **Important symbols/configuration**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating shadowed group password style.
- **Dependencies**:
  - One-to-one group-name alignment expected with [`.../group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/group ).
- **Integration role**: Satisfies tools/libraries that consult gshadow during account/group lookups in test environment.
- **Risks**:
  - Divergence from `/etc/group` can trigger parsing/validation failures that mask `lastlog` bad-option behavior.
- **Study notes**: Demonstrates locked group-password defaults typical for non-interactive system groups.

### `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/passwd`
- **Purpose**: User account fixture used by the `lastlog` test harness.
- **Important symbols/configuration**:
  - Standard fields: `user:x:UID:GID:gecos:home:shell`.
  - Includes root/system users plus `nobody` and `Debian-exim`.
  - Many service accounts use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Primary GIDs must resolve in [`.../group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/group ).
  - Usernames should match [`.../shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/shadow ).
- **Integration role**: Supplies account namespace for `lastlog` argument parsing/execution context.
- **Risks**:
  - Any malformed passwd line can shift failure mode from “bad option” to “account DB parse error.”
- **Study notes**: Fixture is intentionally compact and legacy-like, useful for regression stability across libc/NSS behaviors.

### `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/shadow`
- **Purpose**: Password-aging/authentication metadata fixture for passwd users.
- **Important symbols/configuration**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; most system accounts are `*` (disabled login); `Debian-exim` is `!`.
  - Aging values (`12977/12991`, `0:99999:7`) are consistent across entries.
- **Dependencies**:
  - Username parity with [`.../passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/config/etc/passwd ) is required.
- **Integration role**: Ensures authentication-related file presence so tools don’t fail due to missing shadow data while testing option-error paths.
- **Risks**:
  - Inconsistent user sets between passwd/shadow can produce lookup errors unrelated to target test logic.
- **Study notes**: Presence of mixed lock markers (`*`, `!`) can incidentally exercise differing account-state handling in supporting code.

