# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/config/etc/login.defs

Source group: `group-005203-bd98988105d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static group database fixture for the `chpasswd-PAM/01_chpasswd-e_open_passwd_failure` failure scenario.
- **Important configuration/symbols:** Standard system groups (`root`, `daemon`, `shadow`, `sudo`, etc.), user group `foo:x:1000:`, and `nogroup:x:65534:` for unmapped users.
- **Dependencies:** Must stay consistent with GIDs referenced in `passwd`; consumed by NSS/glibc lookups and shadow utilities during test execution.
- **Integration role:** Provides deterministic group resolution so the failure being tested is about passwd/shadow handling, not group lookup variance.
- **Risks:** Drift with `passwd` (UID/GID mismatch), or accidental membership edits, can change behavior and mask the intended failure path.
- **Study notes:** Mostly Debian-like baseline; no supplementary members listed, which reduces side effects in auth/account tests.

### `config/etc/gshadow`
- **Purpose:** Shadowed group password/admin metadata fixture paired with `group`.
- **Important configuration/symbols:** Most entries use `*` (no usable group password); `crontab` and `Debian-exim` use `x`, indicating password field indirection/managed state.
- **Dependencies:** Must align one-to-one with `group` names; interpreted by shadow/group tools (`gpasswd`, `newgrp`) when relevant.
- **Integration role:** Completes the minimal `/etc` identity dataset expected by PAM/shadow stack in the test sandbox.
- **Risks:** Name mismatch with `group` can trigger unrelated parser/account errors; unusual password markers could alter `newgrp` behavior if invoked.
- **Study notes:** No group admins or members are declared (`::`), keeping fixture minimal and predictable.

### `config/etc/login.defs`
- **Purpose:** Baseline shadow/login policy config used by utilities in the test environment.
- **Important configuration/symbols:**  
  `MAIL_DIR /var/mail`, `FAILLOG_ENAB yes`, `ENV_SUPATH`/`ENV_PATH`, `UID_MIN 1000`, `GID_MIN 100`, `PASS_MAX_DAYS 99999`, `LOGIN_RETRIES 5`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Read by shadow tools (`useradd`, `chpasswd`-adjacent flows) and partially superseded by PAM policy in `/etc/pam.d`.
- **Integration role:** Supplies deterministic defaults so test behavior is reproducible across hosts, while documenting PAM-obsoleted knobs.
- **Risks:** Host/tool version differences may ignore or warn on obsolete keys; policy changes here can create false positives/negatives in failure tests.
- **Study notes:** File explicitly states many controls are PAM-obsoleted; useful when triaging whether behavior comes from `login.defs` vs PAM modules.

### `config/etc/passwd`
- **Purpose:** Account identity fixture for the failure test, including system users and target test user `foo`.
- **Important configuration/symbols:**  
  `foo:x:1000:1000::/nonexistent:/bin/sh`, `root` interactive shell, multiple service accounts, `Debian-exim` with `/bin/false`, `nobody` on UID/GID `65534`.
- **Dependencies:** Must match `shadow` for password state and `group` for primary GIDs.
- **Integration role:** Defines which accounts `chpasswd`/PAM can resolve and update; `foo` is the likely non-system test principal.
- **Risks:** Inconsistency with `shadow` or missing primary groups can shift failures from target condition to account-resolution errors.
- **Study notes:** Password field is `x` for all entries, so credential material is expected in `shadow`.

### `config/etc/shadow`
- **Purpose:** Password aging/credential fixture backing `passwd` for the failure-path test.
- **Important configuration/symbols:**  
  `root` has an MD5-style hash (`$1$...`), many system users are locked with `*`, `Debian-exim` and `foo` locked with `!`; aging fields mostly `:12977:0:99999:7`.
- **Dependencies:** Must stay synchronized with `passwd` usernames; parsed by `chpasswd`, PAM `pam_unix`, and shadow library routines.
- **Integration role:** Critical to reproducing `chpasswd -e` behavior and error handling around passwd/shadow file operations.
- **Risks:** Hash format compatibility differences (legacy `$1$`), or lock-marker changes (`*` vs `!`) can alter auth/update code paths and invalidate expected failure mode.
- **Study notes:** Distinct lock states are useful for coverage: active hash (`root`) vs administratively locked (`!`) vs non-login/system (`*`).

