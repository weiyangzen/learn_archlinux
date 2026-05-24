# Research: sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/login.defs

Source group: `group-007683-a70326288f35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/group`
- **Purpose:** Group database fixture for the `chpasswd` invalid-user test environment.
- **Important symbols/configuration:** Standard system groups plus `crontab` and `Debian-exim`; numeric GIDs are explicit and mostly Debian-style defaults.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role:** Provides group-resolution context while `chpasswd` processes account updates; ensures failures are about user validity, not missing group metadata.
- **Risks:** Drift against `passwd`/`gshadow` (missing or mismatched group names/GIDs) can create false negatives/positives in test outcomes.
- **Study notes:** No user-specific supplemental members are defined; this keeps the fixture minimal and deterministic.

### `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/gshadow`
- **Purpose:** Shadowed group-password fixture paired with `group`.
- **Important symbols/configuration:** Most entries use `*` (group password disabled); `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Line-for-line name alignment with `group` is expected by shadow tooling.
- **Integration role:** Completes NSS/shadow group state so the test runs in a realistic account database layout.
- **Risks:** Inconsistent lock markers (`*` vs `x`) are usually harmless here but could matter if a test later touches group password semantics.
- **Study notes:** Empty admin/member fields keep scope focused on `chpasswd` user handling, not group membership behavior.

### `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/login.defs`
- **Purpose:** Global shadow-suite configuration fixture used by account utilities during test execution.
- **Important symbols/configuration:**  
  `MAIL_DIR`, `PASS_MAX_DAYS/PASS_MIN_DAYS/PASS_WARN_AGE`, `UID_MIN/MAX`, `GID_MIN/MAX`, `LOGIN_RETRIES`, `USERGROUPS_ENAB`, `ENCRYPT_METHOD DES`.
- **Dependencies:** Parsed by shadow utilities (`chpasswd`, `useradd`, etc.); complements PAM behavior but many options are marked PAM-obsoleted.
- **Integration role:** Stabilizes default policy knobs so `chpasswd` behavior is reproducible across test runs.
- **Risks:** `ENCRYPT_METHOD DES` and legacy defaults are weak for production, but acceptable in a fixture; confusion possible because many options are obsolete under PAM.
- **Study notes:** For this specific invalid-user scenario, most values are background context; existence and parseability of the file are likely more important than specific policy choices.

### `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/passwd`
- **Purpose:** Primary account database fixture listing valid local users.
- **Important symbols/configuration:** Includes core accounts (`root`, `daemon`, etc.), `nobody`, and `Debian-exim`; explicit UID/GID, shell, and home fields.
- **Dependencies:** Must align with `shadow` usernames and with `group` GID mappings.
- **Integration role:** Source of truth for user existence checks; critical for triggering the “invalid user” path in `chpasswd`.
- **Risks:** Any accidental addition of the would-be invalid username would invalidate the test intent; UID/GID mismatch can cause unrelated failures.
- **Study notes:** Minimal but realistic Debian-like population helps ensure negative-path testing isn’t confounded by an empty or synthetic passwd file.

### `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/config/etc/shadow`
- **Purpose:** Secure password-aging database fixture corresponding to `passwd`.
- **Important symbols/configuration:**  
  `root` has an MD5-style hash (`$1$...`), many system accounts are locked with `*`, `Debian-exim` is locked with `!`; aging fields mostly `12977/0/99999/7`.
- **Dependencies:** Username set must match `passwd`; aging semantics influenced by `login.defs`.
- **Integration role:** Provides complete credential backend so `chpasswd` can attempt updates and fail specifically on unknown usernames.
- **Risks:** `passwd`/`shadow` name mismatch is a common fixture integrity issue; legacy hash format may surprise readers but is test-fixture-typical.
- **Study notes:** Lock-state variety (`*` vs `!`) may be useful for adjacent tests, though not central to invalid-user detection.

