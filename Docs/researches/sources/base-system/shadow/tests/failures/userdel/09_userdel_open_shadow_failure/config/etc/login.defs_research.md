# Research: sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/config/etc/login.defs

Source group: `group-005557-8c9cbe0f5829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `userdel` failure test case (`09_userdel_open_shadow_failure`), including standard system groups plus target user group `foo`.
- **Important symbols/config:** Group format `name:x:GID:members`; `foo:x:1000:` aligns with user `foo` primary GID. `nogroup` uses `65534`; typical Debian-like IDs are present.
- **Dependencies:** Must stay consistent with [`config/etc/passwd`](#configetcpasswd) (`foo` has GID `1000`) and [`config/etc/gshadow`](#configetcgshadow) (`foo` group metadata exists).
- **Integration role:** Lets test harness verify whether `userdel` touches group state when shadow-file open fails; presence of `foo` group is important when `USERGROUPS_ENAB yes` is active.
- **Risks:** Any mismatch of GID/name across passwd/group would shift failure cause away from “open shadow failure” into account/group consistency errors.
- **Study notes:** Empty member lists indicate primary-group model; this is a controlled, minimal-but-realistic system group map.

### `config/etc/gshadow`
- **Purpose:** Secure group metadata counterpart to `/etc/group` in the same failure fixture.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (locked), while `crontab`, `Debian-exim` use `x`, and `foo:!::` indicates locked group password.
- **Dependencies:** Mirrors names from [`config/etc/group`](#configetcgroup); group set should be 1:1 to avoid parser or sync errors during account operations.
- **Integration role:** Ensures `userdel` path runs with both group databases present, so the tested failure remains specifically about `/etc/shadow` open behavior.
- **Risks:** Divergence between group/gshadow entries can introduce unrelated update/sync failures and mask intended negative-path behavior.
- **Study notes:** Password markers (`*`, `!`, `x`) are intentionally mixed to reflect realistic distro state while keeping non-auth test focus.

### `config/etc/login.defs`
- **Purpose:** Policy/config fixture consumed by shadow tools (`useradd/usermod/userdel/login/su`) during test execution.
- **Important symbols/config:**  
  - `MAIL_DIR /var/mail` (mailbox handling).  
  - `USERGROUPS_ENAB yes` (userdel may remove user-private groups).  
  - `UID_MIN 1000`, `GID_MIN 100` (allocation ranges).  
  - `PASS_*` defaults and logging knobs (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`).  
- **Dependencies:** Parsed by shadow utilities; behavior depends on compile-time/runtime support and PAM environment (many options marked obsolete by PAM).
- **Integration role:** Provides deterministic operational defaults so test behavior isn’t affected by host `/etc/login.defs`; especially relevant to cleanup semantics around user/group deletion.
- **Risks:** If parser behavior changes across shadow versions, warning/obsolete keys may alter logs or exit codes; `USERGROUPS_ENAB yes` can change expected side effects if failure occurs late.
- **Study notes:** Large comments indicate Debian-oriented template; only a small subset materially affects this test case.

### `config/etc/passwd`
- **Purpose:** Account database fixture containing system users plus target user `foo`.
- **Important symbols/config:** Entry `foo:x:1000:1000:foo:/home/foo:/bin/sh`; root/system users included to resemble real system state; `Debian-exim` has `/bin/false`.
- **Dependencies:** Must align with [`config/etc/shadow`](#configetcshadow) for same usernames and with [`config/etc/group`](#configetcgroup) for primary GIDs.
- **Integration role:** Starting state for `userdel foo`; test can compare whether passwd entry is preserved/modified when `/etc/shadow` cannot be opened.
- **Risks:** Username/GID inconsistencies or missing shadow peer entries could produce different failure paths than the one under test.
- **Study notes:** Uses classic 7-field passwd schema; no supplemental groups listed here (handled in group/gshadow).

### `config/etc/shadow`
- **Purpose:** Secure password/aging database fixture; central file for this failure scenario (“open shadow failure”).
- **Important symbols/config:** `foo:!:12977:0:99999:7:::` (locked password, standard aging fields). Most non-login accounts use `*`; root has hashed password.
- **Dependencies:** Username set must match [`config/etc/passwd`](#configetcpasswd); tool logic for `userdel` typically opens/locks/rewrites this file.
- **Integration role:** The test likely forces failure when opening this file (via permissions/locking/injection outside this snippet), and asserts correct abort/rollback behavior.
- **Risks:** If fixture content itself is invalid, test may fail for parse reasons instead of open-failure handling; real hash material in fixtures can be sensitive in other contexts.
- **Study notes:** Presence of complete aging fields ensures parser compatibility across strict implementations; `foo` being locked avoids auth-side variability.

