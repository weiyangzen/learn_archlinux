# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config/etc/gshadow

Source group: `group-005215-cce2df41dc09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `shadow` failure test case under `chpasswd-PAM`.
- **Important symbols/config:** Standard `name:x:GID:members` format; includes many system groups plus test-facing identities like `foo:x:1000:` and memberships (`adm`, `lp`, `users`, etc.).
- **Dependencies:** Must align with `/etc/gshadow` by group name and with `/etc/passwd` primary GIDs (for account/group resolution).
- **Integration role:** Provides group database state that PAM/NSS-dependent account tooling (`chpasswd`, group lookups) will read during the failure scenario.
- **Risks/edge conditions:** Membership mismatches vs `gshadow` appear intentional (for example `tty`, `fax`, `cdrom`, `users`) and can trigger validation or behavior differences depending on parser/check strictness.
- **Study notes:** Compare group-member lists against `gshadow` member/admin fields to identify exactly which inconsistencies are part of this failure fixture.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for the same failure test.
- **Important symbols/config:** `group:passwd:admins:members`; mostly `*` locked group passwords, but `crontab` and `Debian-exim` use `x`; several explicit admin/member assignments for `foo`.
- **Dependencies:** Must map 1:1 by group name to `/etc/group`; interpreted by shadow tools (`gpasswd`, consistency checks) and possibly by PAM-aware utilities indirectly.
- **Integration role:** Supplies the “secure” side of group metadata so the test can exercise behavior when group/gshadow state is irregular.
- **Risks/edge conditions:** Deliberate asymmetry with `/etc/group` (extra admins/members or missing members) can surface failure paths unrelated to password hashing itself.
- **Study notes:** Track whether test assertions rely on these inconsistencies or only on account password-change logic; this affects how narrowly failures should be interpreted.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config/etc/passwd`
- **Purpose:** Account identity fixture for the test environment.
- **Important symbols/config:** `name:passwd:UID:GID:GECOS:home:shell`; service/system users plus `foo:blahblahblah:1000:1000::/home/foo:/bin/false`.
- **Dependencies:** Username/UID/GID linkage to `/etc/group`; password source relationship with `/etc/shadow` (normally `x` in passwd when shadow is authoritative).
- **Integration role:** Defines users that `chpasswd` may target and PAM/NSS resolution context during test execution.
- **Risks/edge conditions:** `foo` uses a direct passwd field (`blahblahblah`) instead of `x`, while `/etc/shadow` also has `foo`; this inconsistency is likely intentional and can force failure/alternate code paths.
- **Study notes:** Verify whether the test expects refusal when passwd/shadow authority is mixed, especially for `-e` (pre-encrypted input) flows.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config/etc/shadow`
- **Purpose:** Secure password/aging fixture for the same accounts in `/etc/passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:flag`; root has MD5-style hash (`$1$...`), most system users are `*`, and `Debian-exim`/`foo` are locked with `!`; `lastchg` mostly `12977`.
- **Dependencies:** Must align by username with `/etc/passwd`; consumed directly by `chpasswd`/PAM modules for authentication and password update policy.
- **Integration role:** Central source for password state in the failure test; likely where `chpasswd -e` update behavior and aging/time logic are exercised.
- **Risks/edge conditions:** Locked entries (`!`), non-login shells, and aging values can cause failures that may be mistaken for hashing-format issues if not isolated.
- **Study notes:** For `time_0` case interpretation, focus on how `lastchg/min/max` interacts with mocked/current time and whether locked users are expected to be mutable by `chpasswd -e`.

