# Research: sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config/etc/gshadow

Source group: `group-005831-3eb9f2068c58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config/etc/group`
- **Purpose:** Group database fixture for a `gpasswd` denial-path test (`myuser` trying to change a group password).
- **Important symbols/config:** Standard `/etc/group` 4-field entries (`name:x:gid:members`). Key test entry is `foo:x:1000:` with no explicit members.
- **Dependencies:** Must align with `/etc/passwd` primary GID mapping (`myuser` has GID `1000`) and `/etc/gshadow` group-security metadata for `foo`.
- **Integration role:** Provides group namespace and IDs consumed by NSS/libshadow during test execution.
- **Risks:** If parser behavior changes around implicit membership via primary GID (not listed in members), test expectations may shift.
- **Study notes:** `myuser` is not listed as a supplemental member anywhere; effective relation to `foo` is via primary GID only.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture controlling group passwords/admins/members for `gpasswd`.
- **Important symbols/config:** `/etc/gshadow` format (`name:passwd:admins:members`). `foo:*::` indicates no usable group password and no admins/members. Most groups use `*`; some (`crontab`, `Debian-exim`) use `x`.
- **Dependencies:** Must stay name-aligned with `/etc/group`; `gpasswd` authorization logic reads this file for admin/password state.
- **Integration role:** Primary source for whether a non-root user can change a group password in this scenario.
- **Risks:** Semantics of `*`/`x` markers are implementation-sensitive; changing them can silently flip auth outcomes.
- **Study notes:** Absence of `myuser` in `admins` for `foo` is central to a denied-change test path.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config/etc/passwd`
- **Purpose:** User/account fixture for identity and primary-group mapping.
- **Important symbols/config:** `myuser:x:1001:1000:::/bin/bash` and `foo:x:1000:1000:::/bin/false`. `myuser` primary group is `foo` (GID `1000`).
- **Dependencies:** UID/GID links to `/etc/group`; account names must match `/etc/shadow`.
- **Integration role:** Establishes actor account (`myuser`) and group relationship used by `gpasswd` permission checks.
- **Risks:** Having both user `foo` and group `foo` is valid but can confuse readers/tools if assumptions are weak.
- **Study notes:** `myuser` has interactive shell, so the fixture models a real invoking user rather than a locked service account.

### `sources/base-system/shadow/tests/grouptools/gpasswd/23_gpasswd_change_passwd-myuser-denied/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for accounts in the test environment.
- **Important symbols/config:** `myuser::12977:0:99999:7:::` has an empty password field; `foo:!:` and `Debian-exim:!:` are locked. Most system users are `*`.
- **Dependencies:** Must match usernames in `/etc/passwd`; login/auth state can affect command execution context in some harnesses.
- **Integration role:** Completes account security state so `gpasswd` runs against realistic shadow-backed user records.
- **Risks:** Empty password for `myuser` may behave differently across PAM/configurations if interactive auth is involved.
- **Study notes:** For this specific `gpasswd` denial case, group-admin metadata in `gshadow` is likely more decisive than account password hashes, but shadow state still defines baseline account validity.

