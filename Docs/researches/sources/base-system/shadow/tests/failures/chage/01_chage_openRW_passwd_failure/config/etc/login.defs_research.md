# Research: sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/login.defs

Source group: `group-005173-0b8e36900231`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/group`
- **Purpose:** Group database fixture for the test environment; provides primary/supplementary group namespace used by account tools.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:` for the test user; `nogroup` at GID `65534`.
- **Dependencies:** Must stay consistent with `passwd` GIDs (notably `foo` with GID `1000`) and `gshadow` group names.
- **Integration role:** Baseline identity data loaded alongside `passwd`/`shadow` during `chage` failure-path execution.
- **Risks:** Missing membership fields are valid but can hide test intent; if `foo` group entry is removed or GID changes, user/group consistency checks may fail before the targeted passwd-open failure.
- **Study notes:** Verify one-to-one name coverage with `gshadow`; confirm the test is about file-open failure, not group-resolution failure.

## `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/gshadow`
- **Purpose:** Shadowed group-password/admin database companion to `group`.
- **Important symbols/config:** Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Group names must align with `group`; consumed by shadow suite utilities when group shadow info is consulted.
- **Integration role:** Completes realistic `/etc` auth/account fixture so `chage` runs in a normal-looking NSS/shadow context.
- **Risks:** `*` vs `x` semantics differ; accidental edits could change auth behavior and mask the intended failure trigger.
- **Study notes:** This file appears mostly completeness scaffolding; no explicit group admins/members are set.

## `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow utilities, including password aging defaults and UID/GID allocation ranges.
- **Important symbols/config:**  
  - Aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - IDs: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`  
  - Paths/env: `ENV_SUPATH`, `ENV_PATH`, `MAIL_DIR`
- **Dependencies:** Read by shadow tools (including `chage` behavior in broader suite context); complements per-user aging fields in `shadow`.
- **Integration role:** Establishes deterministic defaults so the test isolates the target failure (passwd RW open path) rather than policy variance.
- **Risks:** Large file with many legacy/obsolete comments can distract from effective keys; changing defaults may alter expected warnings/messages.
- **Study notes:** For this case, password-aging keys are likely most relevant; much of the file is generic Debian baseline noise for realism.

## `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/passwd`
- **Purpose:** Primary account database fixture; includes system users and test user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/nonexistent:/bin/sh`; service users mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies:** Must match `shadow` usernames and `group` GIDs; `x` indicates shadow passwords are in `shadow`.
- **Integration role:** Central file for the scenario name (`openRW_passwd_failure`) since `chage` likely attempts RW access in this test path.
- **Risks:** `foo` home `/nonexistent` can produce unrelated side effects in other tests; mismatched UID/GID/name alignment would cause early failures unrelated to RW-open logic.
- **Study notes:** Presence of `foo` with normal UID/GID suggests this is the target principal for `chage` operations.

## `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/config/etc/shadow`
- **Purpose:** Secure password/aging database fixture tied to `passwd`.
- **Important symbols/config:**  
  - Root has MD5-crypt hash prefix `$1$...` (legacy format).  
  - Most system users `*` (locked/non-login).  
  - `Debian-exim:!` and `foo:!` (explicitly locked).  
  - Aging fields mostly `12977:0:99999:7`.
- **Dependencies:** Username parity with `passwd`; aging semantics interact with `login.defs` defaults and `chage` logic.
- **Integration role:** Provides realistic aging/password state while the test exercises a passwd file RW-open failure path.
- **Risks:** Epoch-day values are static/old and may produce date-dependent output differences if tooling formats relative dates; lock markers (`!`/`*`) can change command behavior if modified.
- **Study notes:** Cross-check `foo` exists here with locked password and standard aging fields, supporting controlled `chage` test execution without interactive auth paths.

