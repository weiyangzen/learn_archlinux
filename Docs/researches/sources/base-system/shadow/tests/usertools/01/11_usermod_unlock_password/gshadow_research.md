# Research: sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password/gshadow

Source group: `group-007291-45fafbbfc6cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password/group`
- **Purpose:** Fixture for `/etc/group` state in the `usermod` unlock-password test case.
- **Important symbols/config:** Standard `group_name:password:GID:members` entries; `test1:x:1000:` defines the primary group for test user `test1`.
- **Dependencies:** Must stay consistent with `passwd` (`test1` GID `1000`) and `gshadow` group names.
- **Integration role:** Provides group database context so `usermod` operations run with realistic account/group mappings.
- **Risks:** Any name/GID mismatch with `passwd` or missing `test1` group can cause unrelated lookup failures and hide real `-U` behavior.
- **Study notes:** Most system groups are baseline noise; `test1` and cross-file consistency are the key assertions.

### FILE: `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` alongside group data.
- **Important symbols/config:** `test1:!::` indicates locked group password state; many system groups use `*` (non-usable password), some (`crontab`, `Debian-exim`) use `x`.
- **Dependencies:** Mirrors group names from `group`; parser expects same ordering/schema (`group:passwd:admins:members`).
- **Integration role:** Ensures `usermod -U` test runs with full shadowed group metadata present.
- **Risks:** If `usermod` code or test harness incorrectly touches `gshadow`, this file helps detect unintended side effects.
- **Study notes:** In this scenario, group-password lock for `test1` is distinct from account-password lock in `/etc/shadow`.

### FILE: `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password/passwd`
- **Purpose:** Fixture for `/etc/passwd` user identity and shell/home metadata.
- **Important symbols/config:** `test1:x:1000:1000::/home/test1:/bin/sh`; `x` means password stored in `/etc/shadow`.
- **Dependencies:** Username/GID must align with `group`; username must align with `shadow`.
- **Integration role:** Provides account record that `usermod` targets while password-state change is expected in `shadow`.
- **Risks:** If UID/GID/name drift occurs, test may fail before password unlock logic is exercised.
- **Study notes:** This file should remain mostly unchanged by unlock-password behavior; it is control-plane identity data.

### FILE: `sources/base-system/shadow/tests/usertools/01/11_usermod_unlock_password/shadow`
- **Purpose:** Core fixture for `/etc/shadow`, where `usermod -U` effect is validated.
- **Important symbols/config:** `test1:$1$12345678$0jEt1CYOyE.5NxWFMZyZy1:@TODAY@:0:99999:7:::` shows an **unlocked** hash (no leading `!`); `@TODAY@` is a test placeholder token for last-change day.
- **Dependencies:** Must match `passwd` usernames; test harness must substitute `@TODAY@` deterministically.
- **Integration role:** Likely expected post-state for unlock operation (or baseline for idempotence check) while other locked service accounts (e.g., `Debian-exim:!`) verify target scoping.
- **Risks:** Date-token substitution failures or hash-prefix handling bugs (`!` removal) can produce false negatives/positives.
- **Study notes:** For unlock semantics, the critical check is transition from `!<hash>` to `<hash>` for target user only, with aging fields preserved.

