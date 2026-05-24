# Research: sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/config/etc/login.defs

Source group: `group-005236-231639fedf0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for `gpasswd` failure test `05_gpasswd-r_group_open_failure`.
- **Important symbols/config:** Standard Debian-like system groups plus:
  - `users:x:100:foo` (explicit member `foo`)
  - `foo:x:1000:` (group exists, no listed members)
- **Dependencies:** Must stay name-aligned with `gshadow` entries; member names ideally map to accounts in `passwd`.
- **Integration role:** One of the two core files `gpasswd` reads/writes (`/etc/group` + `/etc/gshadow`) when removing/resetting group password (`-r`).
- **Risks:** `foo` appears as a member but no `foo` user exists in provided `passwd`; this inconsistency can affect behavior or warnings in tools that validate membership.
- **Study notes:** For this specific failure case, the trigger is likely filesystem-level (open/read/write failure), not semantic group content.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group`.
- **Important symbols/config:** One entry per group; mostly `*` (locked/no usable group password), with `crontab:x::` and `Debian-exim:x::` as notable variants.
- **Dependencies:** Must remain structurally synchronized with `group` (same group names, compatible member/admin lists).
- **Integration role:** `gpasswd` updates this file for password/admin/member operations; mismatch or access failure here is central to negative-path testing.
- **Risks:** Divergence from `group` would introduce a different failure mode than intended (consistency/parsing vs open failure).
- **Study notes:** Confirm whether harness expects failure while opening `group`, `gshadow`, or both; expected stderr often depends on which open fails first.

### `config/etc/login.defs`
- **Purpose:** Baseline shadow-utils runtime defaults for the test environment.
- **Important symbols/config likely relevant here:** `SYSLOG_SG_ENAB yes`, `SYSLOG_SU_ENAB yes`, UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`), password aging defaults.
- **Dependencies:** Read by multiple shadow tools; indirectly influences behavior/logging but not group file format itself.
- **Integration role:** Provides realistic distro-like config so test execution matches normal shadow-utils expectations.
- **Risks:** Large legacy/default file can hide test-relevant knobs; if a test unintentionally relies on one setting, portability may suffer.
- **Study notes:** For `gpasswd -r` open-failure scenarios, this is probably ambient context; still useful to check logging side effects and error-path noise.

### `config/etc/passwd`
- **Purpose:** Account database fixture for the same isolated test root.
- **Important symbols/config:** System users only; notably no `foo` account present.
- **Dependencies:** Pairs with `shadow`; referenced indirectly by group-management tools for name resolution.
- **Integration role:** Supplies baseline user namespace so group-related operations run in a realistic account set.
- **Risks:** Missing `foo` user vs `group` member `foo` may create secondary warnings/edge behavior if code validates members.
- **Study notes:** If debugging unexpected output, verify whether `gpasswd` path under test queries passwd membership or only group file I/O.

### `config/etc/shadow`
- **Purpose:** Secure password database paired with `passwd`.
- **Important symbols/config:** Locked system accounts (`*`), disabled `Debian-exim` (`!`), root has a hash; aging fields populated.
- **Dependencies:** Name-aligned with `passwd`.
- **Integration role:** Mostly environmental completeness for shadow-utils suite; not the primary target for `gpasswd` group-open failure.
- **Risks:** Stale hash formats/aging values are usually benign here, but malformed lines would create unrelated parser failures.
- **Study notes:** In this test case, treat `shadow` as supporting fixture unless harness explicitly invokes auth/account checks during setup.

