# Research: sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/login.defs

Source group: `group-005248-96bbba36e0ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/group`
- **Purpose**: Group database fixture for a `gpasswd` failure test case (`gshadow openRO failure`).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus `foo:x:1000:`.
  - Uses classic `/etc/group` format: `name:passwd_placeholder:gid:members`.
- **Dependencies**:
  - Must align with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/gshadow ) for same group names.
  - GID ranges implicitly tie to settings in [`login.defs`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/login.defs ).
- **Integration role**: Input dataset read by shadow utilities during test execution; provides target group entries for `gpasswd`.
- **Risks**:
  - Cross-file mismatch risk (group present here but not synchronized elsewhere) can change failure mode.
  - Minimal member lists may hide member-update edge cases.
- **Study notes**: `foo` exists as a test-specific non-system group likely used as mutation target.

### `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/gshadow`
- **Purpose**: Shadowed group credential/admin fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries use `*`; some use `x` (`crontab`, `Debian-exim`), and `foo:*::`.
- **Dependencies**:
  - Name alignment with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/group ) is critical for `gpasswd` behavior.
  - Test name indicates this file is expected to be opened in read-only/failing write context (permission/mount setup likely outside this file).
- **Integration role**: Primary write target for `gpasswd` group password/admin/member updates; central to this failure scenario.
- **Risks**:
  - Any accidental writability of this file may invalidate the intended negative test.
  - Non-uniform password markers (`*` vs `x`) can introduce parser/behavior differences across versions.
- **Study notes**: File content alone does not encode RO mode; failure trigger likely comes from harness filesystem permissions.

### `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/login.defs`
- **Purpose**: Baseline shadow/login policy config for deterministic utility behavior in test environment.
- **Important symbols/config**:
  - `MAIL_DIR /var/mail`, `ENV_SUPATH`, `ENV_PATH`.
  - Logging/auth knobs: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`.
  - Identity ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_WARN_AGE 7`.
- **Dependencies**:
  - Parsed by shadow suite tools; may affect default policy interpretation during account/group operations.
  - Interacts conceptually with `/etc/passwd`, `/etc/group`, `/etc/shadow` ranges and semantics.
- **Integration role**: Environment normalization so test behavior is reproducible across hosts.
- **Risks**:
  - Large, distro-style config includes many unrelated knobs; changes can unintentionally alter test outcomes.
  - Some options are marked obsolete/PAM-handled; version differences may produce warnings/noise.
- **Study notes**: This appears generic fixture config, not specific to the RO gshadow failure trigger.

### `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/passwd`
- **Purpose**: User account fixture for shadow utilities in this test sandbox.
- **Important symbols/config**:
  - Standard system users and service accounts (`root`, `daemon`, `www-data`, `Debian-exim`).
  - No explicit `foo` user entry, despite `foo` group existing in group/gshadow fixtures.
- **Dependencies**:
  - Must stay coherent with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/shadow ) entries.
  - Group IDs should map to [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/group ).
- **Integration role**: Provides account namespace for tools that resolve user/group relationships during `gpasswd` operations.
- **Risks**:
  - Missing user/group correspondence can shift command behavior if tests assume named users exist.
  - Legacy shell/home defaults might differ from modern hardened baselines.
- **Study notes**: Presence of only system/service users suggests minimal fixture scope for group-management failure paths.

### `sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/shadow`
- **Purpose**: Password-aging and credential shadow fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Root has hashed password (`$1$...`, MD5-crypt style).
  - Most other accounts locked with `*`; `Debian-exim` uses `!`.
  - Uniform aging fields (`:12977/12991:0:99999:7` pattern).
- **Dependencies**:
  - Entry names must match [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/gpasswd/09_gpasswd_gshadow_openRO_failure/config/etc/passwd ).
  - Shadow utilities read this for account state while executing related commands.
- **Integration role**: Completes NSS-style account fixture set for the test rootfs/config tree.
- **Risks**:
  - Hardcoded historic hash/timestamps are brittle if tests begin asserting policy strength/time semantics.
  - Inconsistency with `/etc/passwd` would cause auth/account lookup failures unrelated to the target test.
- **Study notes**: Likely incidental to `gpasswd` RO failure, but required for a realistic shadow tool environment.

