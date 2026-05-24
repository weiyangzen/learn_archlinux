# Research: sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/config/etc/login.defs

Source group: `group-005332-9922bd7ad90b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for a `grpck` failure test case (`03_grpck_system_gshadow_open_failure`).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus `foo:x:1000:`.
  - `x` in password field indicates shadowed group passwords (paired with `gshadow`).
  - No explicit member lists in this file.
- **Dependencies**:
  - Cross-validated by `grpck` against `config/etc/gshadow`.
  - GIDs should align with primary GIDs used in `config/etc/passwd`.
- **Integration role**:
  - Acts as the canonical non-shadow group source while `grpck` exercises consistency/error handling.
- **Risks / edge points**:
  - `foo` group exists without a corresponding user in `passwd` (not inherently invalid, but useful test data).
  - This file itself looks structurally valid; failure likely comes from forced `gshadow` open behavior, not syntax here.
- **Study notes**:
  - For `grpck`, structural validity alone is insufficient; runtime access to `gshadow` is part of the check path.

### `config/etc/gshadow`
- **Purpose**: Shadow group database counterpart to `group`, used by `grpck` for synchronized validation.
- **Important symbols/config**:
  - Entry-per-group alignment with `group` including `foo`.
  - Format is `group:passwd:admins:members`; most entries use `*` (locked), some use `x` (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Must stay in 1:1 sync with `config/etc/group` group names.
  - Read/open behavior is central to this test’s scenario (`...gshadow_open_failure`).
- **Integration role**:
  - The key file whose open/read path is likely intentionally broken by test harness/environment to trigger failure handling.
- **Risks / edge points**:
  - Any name drift vs `group` would trigger consistency errors, but no obvious drift is present in this snapshot.
  - `x` in password field is unusual in modern practice, but acceptable as fixture data.
- **Study notes**:
  - Since contents appear coherent, this test likely validates error reporting on I/O failure rather than semantic mismatch.

### `config/etc/login.defs`
- **Purpose**: Baseline Shadow suite configuration included in fixture rootfs (`MAIL_DIR`, UID/GID ranges, logging/auth defaults).
- **Important symbols/config**:
  - `UID_MIN 1000`, `GID_MIN 100`, `GID_MAX 60000`.
  - `USERGROUPS_ENAB yes`, `SYSLOG_SG_ENAB yes`, `FAILLOG_ENAB yes`.
  - Many legacy options marked obsolete-by-PAM.
- **Dependencies**:
  - Consumed by multiple shadow tools (`useradd`, `groupadd`, login-related utilities), not just `grpck`.
- **Integration role**:
  - Provides realistic environment defaults so tests run under expected shadow behavior knobs.
- **Risks / edge points**:
  - Mostly non-critical to direct `grpck` group/gshadow open checks.
  - Could affect behavior if test indirectly invokes tools influenced by GID policy or logging options.
- **Study notes**:
  - Treat as environmental config; likely not the primary fault trigger in this specific failure case.

### `config/etc/passwd`
- **Purpose**: User account database fixture for cross-reference checks (group ownership, member name validation).
- **Important symbols/config**:
  - System users only; includes `Debian-exim` and `nobody`.
  - Primary GIDs map to groups in `group` (e.g., `nobody:65534` -> `nogroup`).
- **Dependencies**:
  - `grpck` may use this to validate that listed group members/users exist.
  - Paired with `config/etc/shadow` for password-aging/account metadata.
- **Integration role**:
  - Supports realism and consistency validation context around group data.
- **Risks / edge points**:
  - No `foo` user despite `foo` group; valid but intentional asymmetry for test realism.
- **Study notes**:
  - Appears internally consistent with provided `group`/`shadow` snapshot; not an obvious failure origin.

### `config/etc/shadow`
- **Purpose**: Shadow password database fixture accompanying `passwd`.
- **Important symbols/config**:
  - `root` has MD5-style hash (`$1$...`), others mostly `*`/`!` locked.
  - Standard aging fields present (`max 99999`, `warn 7`).
- **Dependencies**:
  - Must align by username with `passwd`.
  - Typically unrelated to `grpck`’s direct `group`/`gshadow` I/O path.
- **Integration role**:
  - Completes full `/etc` account dataset for deterministic test environment behavior.
- **Risks / edge points**:
  - Weak hash algorithm for `root` by modern standards, but acceptable in test fixtures.
  - No visible structural inconsistency with `passwd`.
- **Study notes**:
  - Useful for holistic fixture completeness; likely peripheral to the named `gshadow open failure` condition.

