# Research: sources/base-system/shadow/tests/su/04/config/etc/login.defs

Source group: `group-006948-9bd42b882ce4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/04/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for `shadow` `su` test case `04`; defines baseline group database the test environment will read.
- **Important symbols/config**:
  - Standard system groups (`root`, `tty`, `sudo`, etc.) with fixed low GIDs.
  - Test-specific principal: `myuser:x:424242:`.
  - `x` in password field indicates shadowed group passwords (paired with `gshadow`).
- **Dependencies**: Must stay consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/passwd) primary GIDs and [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/gshadow).
- **Integration role**: Provides group-name/GID resolution for `su` behavior and account lookups inside the test harness.
- **Risks**:
  - GID drift against `passwd` can cause misleading failures.
  - Missing supplementary members may hide bugs around group propagation.
- **Study notes**: Verify whether test `04` expects only primary-group behavior or also supplementary-group checks.

### `sources/base-system/shadow/tests/su/04/config/etc/gshadow`
- **Purpose**: Companion shadow-group database fixture for the same `su` test environment.
- **Important symbols/config**:
  - Mostly `*` in password field (effectively unusable group password).
  - A few entries use `x` (`crontab`, `Debian-exim`, `myuser`), creating mixed password-field semantics.
  - Empty admin/member lists across all groups.
- **Dependencies**: Mirrors group names in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/group); consumed by shadow/group tools and NSS.
- **Integration role**: Ensures group shadowing is present so `su`/account code paths run with realistic `/etc/gshadow`.
- **Risks**:
  - Any group-name mismatch with `group` can break parsing or trigger fallback paths.
  - Mixed `*` vs `x` may be intentional; changing it can alter authentication edge-case coverage.
- **Study notes**: Check whether test `04` exercises group-password logic or just requires file presence.

### `sources/base-system/shadow/tests/su/04/config/etc/login.defs`
- **Purpose**: Policy/config fixture for login/shadow utilities in this test scenario.
- **Important symbols/config**:
  - `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes` (su/newgrp logging enabled).
  - `SU_NAME su`, `ENV_SUPATH`, `ENV_PATH` (command name/path shaping for `su -`).
  - `TTYGROUP tty`, `TTYPERM 0600` (TTY ownership/mode defaults).
  - Password-aging defaults (`PASS_MAX_DAYS 99999`, etc.), UID/GID ranges, retry/timeouts.
- **Dependencies**: Parsed by shadow utilities; behavior may still be overridden by PAM (explicitly documented in file comments).
- **Integration role**: Controls non-PAM or fallback behavior and environment shaping during `su` tests.
- **Risks**:
  - Test fragility if host/runtime PAM config overrides expected effects.
  - Config options marked obsolete/handled by PAM can mislead future maintainers.
- **Study notes**: For failures, validate whether assertions target `login.defs` effects or PAM module behavior.

### `sources/base-system/shadow/tests/su/04/config/etc/passwd`
- **Purpose**: User account database fixture for test `04`.
- **Important symbols/config**:
  - Standard system/service accounts plus:
    - `myuser:x:424242:424242::/home:/bin/bash`
    - `testsuite::424243:424243::/home:/bin/bash` (empty passwd field in `passwd` entry).
  - Shell variance (`/bin/bash`, `/bin/sh`, `/bin/false`) supports account-state coverage.
- **Dependencies**: Must align with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/shadow) for shadowed passwords and with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/group) for primary GIDs.
- **Integration role**: Primary identity source for username→UID/GID/home/shell resolution during `su` execution.
- **Risks**:
  - `testsuite` exists in `passwd` but not in `shadow`, which can intentionally trigger fallback/edge behavior; accidental edits could remove this coverage.
  - Nonexistent homes (`/home` generic) may affect shell startup side effects in integration tests.
- **Study notes**: Confirm whether missing shadow entry for `testsuite` is the core condition under test.

### `sources/base-system/shadow/tests/su/04/config/etc/shadow`
- **Purpose**: Shadow password/aging fixture paired with `passwd`.
- **Important symbols/config**:
  - `root` and `myuser` have explicit hashes (`$1$...` MD5-crypt format).
  - Many system users use `*` (non-login), `Debian-exim` uses `!` (locked).
  - Aging fields present (`lastchg:min:max:warn`) with broad defaults.
- **Dependencies**: Must match usernames in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/04/config/etc/passwd); parsed by `su`/PAM/shadow libs.
- **Integration role**: Drives authentication outcomes (valid hash vs locked vs disabled) for test accounts in `su` flows.
- **Risks**:
  - `passwd`/`shadow` user-set mismatch can change expected authentication path.
  - MD5 hashes are weak by modern standards, but likely intentional as deterministic test fixtures.
- **Study notes**: Map which credentials the test harness supplies for `myuser`/`root`; verify expected result for accounts absent from `shadow` (e.g., `testsuite`).

