# Research: sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/config/etc/gshadow

Source group: `group-006860-b0b8ee451008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/config/etc/group`
- **Purpose:** Group database fixture for the `passwd -u root` test scenario.
- **Important symbols/configuration:** Standard system groups (`root` GID 0, `sudo` 27, `users` 100, `nogroup` 65534) plus test-local `foo:x:1000:`.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs (e.g., `foo` user uses GID 1000) and with `/etc/gshadow` group-name set.
- **Integration role:** Provides group resolution context while `shadow` tools operate on account state; prevents unrelated lookup failures during test execution.
- **Risks:** Missing or mismatched group IDs can cause noisy failures unrelated to password unlock behavior.
- **Study notes:** Verify every passwd GID has a matching group entry when extending this fixture.

### FILE: `sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/config/etc/gshadow`
- **Purpose:** Secure group-password/admin/member fixture paired with `/etc/group`.
- **Important symbols/configuration:** Most entries are `*` (no valid group password); `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Group names must align 1:1 with `/etc/group`; format must remain valid for shadow-utils parsers.
- **Integration role:** Ensures group-shadow files are present and parseable so test focus remains on user password unlock logic.
- **Risks:** Divergence from `/etc/group` can trigger consistency errors that mask the root-password test signal.
- **Study notes:** If test harness runs integrity checks (`grpck`/`pwck`-like), this file is part of the pass/fail surface.

### FILE: `sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/config/etc/passwd`
- **Purpose:** Account identity fixture (UID/GID/shell/home) with shadow password indirection.
- **Important symbols/configuration:** `root:x:0:0:...:/bin/bash` (password stored in shadow via `x`); service accounts mostly `/bin/sh`; `Debian-exim` and `foo` use `/bin/false`.
- **Dependencies:** Usernames must align with `/etc/shadow`; primary GIDs must exist in `/etc/group`.
- **Integration role:** Supplies non-secret account metadata while `passwd` modifies auth state in `/etc/shadow`.
- **Risks:** If `root` passwd field stops being `x`, behavior under test changes (shadow bypass). Account/shell mismatches could introduce side effects in test setup scripts.
- **Study notes:** Keep this file mostly static for this case; root unlock semantics are expected to be validated through `/etc/shadow` changes.

### FILE: `sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/config/etc/shadow`
- **Purpose:** Core authentication-state fixture for the unlock test.
- **Important symbols/configuration:**  
  - `root:$1$...` has an actual hash (MD5-crypt format marker `$1$`).  
  - Most system users use `*` (non-login via password).  
  - `Debian-exim` and `foo` use `!` (locked password).  
  - Aging fields follow `lastchg:min:max:warn` style (`12977/12991:0:99999:7`).
- **Dependencies:** Must match usernames in `/etc/passwd`; root passwd field in `/etc/passwd` must remain `x`.
- **Integration role:** Primary target of `passwd -u root`; this file captures whether unlock produces a valid hash, unlocked marker, or empty password field.
- **Risks:** Empty password field for `root` after unlock is high-impact (potential passwordless root auth path, PAM-dependent). Legacy hash type (`$1$`) is weak but acceptable for deterministic fixtureing.
- **Study notes:** In adjacent test logic, confirm exact postcondition checked for root’s second field (not just command exit code), since this case is explicitly “unlock to empty.”

