# Research: sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/login.defs

Source group: `group-005601-58ba5b105834`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for a `usermod` failure test case (`change_uid` + shadow rename failure path).
- **Important entries:** System groups plus `foo:x:1000:foo`; this ties user `foo` to primary/supplementary group context.
- **Dependencies:** Must stay consistent with `/etc/passwd` (`foo` UID/GID mapping) and `/etc/gshadow` (`foo:*::foo`).
- **Integration role:** Used by shadow test harness to emulate real NSS local files while `usermod` mutates account metadata.
- **Risks/study notes:** Any mismatch with passwd/gshadow can cause failures unrelated to rename logic (false positives).

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/gshadow)
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important entries:** Most groups use `*` (no valid group password); `foo:*::foo` keeps `foo` as member.
- **Dependencies:** Name/GID alignment with `/etc/group`; parser behavior depends on 4-field `name:passwd:admins:members` format.
- **Integration role:** Ensures `usermod` paths touching group membership/shadowed group data run against realistic files.
- **Risks/study notes:** Editing membership here without matching `/etc/group` introduces fixture inconsistency and noisy failures.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/login.defs)
- **Purpose:** Global shadow-tools defaults consumed by account-management binaries.
- **Important config:** `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`, `MAIL_DIR /var/mail`, password-aging defaults.
- **Dependencies:** Read by `useradd/usermod/userdel`; interacts with PAM era behavior but many options are documented as PAM-obsoleted.
- **Integration role:** Stabilizes test behavior so UID/GID policy and side effects are deterministic.
- **Risks/study notes:** Large legacy template; most keys are irrelevant to this specific failure, but malformed syntax can break parser startup.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/passwd)
- **Purpose:** Primary account DB fixture for the `usermod` UID-change scenario.
- **Important entries:** `foo:x:1000:1000:::/bin/false` is the target-like user; standard system/service accounts present.
- **Dependencies:** Must match `/etc/shadow` by username and `/etc/group` for GID `1000` (`foo` group).
- **Integration role:** `usermod -u` would update UID here; test likely validates behavior when related shadow file update/rename fails.
- **Risks/study notes:** Inconsistent shells/home fields are intentional in fixtures but can affect unrelated test paths if reused broadly.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/usermod/05_usermod_change_uid_shadow_rename_failure/config/etc/shadow)
- **Purpose:** Password-aging/auth DB paired with `/etc/passwd`; central to rename-failure path naming.
- **Important entries:** `foo:!` and many service accounts `*` are locked; root has hashed password and aging fields.
- **Dependencies:** One-to-one username mapping with `/etc/passwd`; strict colon-field formatting required.
- **Integration role:** Failure case likely exercises atomic write/rename handling of this file during `usermod` operations.
- **Risks/study notes:** If this file is missing, malformed, or desynced from passwd, errors may occur before rename logic is reached, masking target behavior.

