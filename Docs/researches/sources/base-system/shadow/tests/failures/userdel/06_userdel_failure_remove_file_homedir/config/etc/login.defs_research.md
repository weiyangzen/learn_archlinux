# Research: sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/login.defs

Source group: `group-005545-ad4da1d025b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/group)
- **Purpose:** Group database fixture for a `userdel` failure test scenario.
- **Important entries:** `foo:x:1000:foo` defines primary group `foo` (GID 1000) with member `foo`; standard system groups are present to look like a realistic `/etc/group`.
- **Dependencies:** Must stay consistent with `/etc/passwd` (`foo` has GID 1000) and `/etc/gshadow` (`foo:*::foo`).
- **Integration role:** `userdel` and related shadow tools use this to remove user references and optionally remove user-private groups.
- **Risks:** Inconsistency across `group`/`gshadow` can invalidate test intent; if `foo` membership is altered, expected cleanup/failure path may change.
- **Study notes:** This fixture isolates one normal user among many system groups, minimizing side effects in parser/lookup logic.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/gshadow)
- **Purpose:** Shadowed group-password fixture paired with `/etc/group`.
- **Important entries:** `foo:*::foo` mirrors group `foo`; most groups use `*` or `x` placeholders and empty admin/member lists.
- **Dependencies:** Must align 1:1 with `/etc/group` group names; shadow utilities expect structural parity.
- **Integration role:** Validates `userdel` handling of secure group metadata cleanup during account deletion attempts.
- **Risks:** Missing/mismatched `foo` entry can shift failure cause from home-dir removal to account DB inconsistency.
- **Study notes:** Presence of legacy/system groups suggests test aims at realistic full-file rewrite behavior, not minimal synthetic files.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/login.defs)
- **Purpose:** Global shadow suite config controlling defaults for account tools in the test environment.
- **Important configuration:** `MAIL_DIR /var/mail`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`), password aging defaults.
- **Dependencies:** Read by `useradd/usermod/userdel` logic; comments note some behavior now PAM-driven, but shadow tools still parse key settings.
- **Integration role:** Provides deterministic policy context so failure under test is tied to home-directory file removal, not missing config.
- **Risks:** If `USERGROUPS_ENAB` or related defaults change, post-delete group cleanup expectations may differ; test portability depends on parser compatibility.
- **Study notes:** This is a Debian-style template, intentionally broad; only a subset likely influences this specific `userdel` failure case.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/passwd)
- **Purpose:** Primary account database fixture for deletion test.
- **Important entries:** `foo:x:1000:1000::/home/foo:/bin/false` defines target account with home dir `/home/foo`; many standard system users included.
- **Dependencies:** Must match `/etc/shadow` for login/password state and `/etc/group` for GID mapping.
- **Integration role:** `userdel` identifies target user, home path, UID/GID from this file before attempting removal and file edits.
- **Risks:** Changing `foo` shell/home/GID can alter code path; missing `foo` breaks test setup entirely.
- **Study notes:** `/bin/false` indicates non-login account, but deletion logic still exercises home-directory cleanup path.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/shadow)
- **Purpose:** Secure password-aging fixture complementing `/etc/passwd`.
- **Important entries:** `foo:!:...` marks `foo` as locked; standard aging fields (`lastchg:min:max:warn`) are populated uniformly.
- **Dependencies:** Username set must match `/etc/passwd`; tools update/remove both files atomically during account deletion.
- **Integration role:** Ensures `userdel` exercises shadow-file entry removal even when account is locked.
- **Risks:** Desync with `/etc/passwd` can cause different failure modes (lookup/write errors) unrelated to home-dir file removal.
- **Study notes:** Locked password state is useful to prove deletion behavior is independent of authentication usability.

