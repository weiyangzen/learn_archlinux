# Research: sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/gshadow

Source group: `group-007411-261b80832fd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `usermod_locked_shadow` test; defines primary and supplementary group topology.
- **Important symbols/config:**
  - Format: `group:passwd:GID:members`.
  - Most entries use `x` in password field (expects secure group data elsewhere).
  - `foo` appears as a normal user-owned group (`foo:x:1000:`) and as member of several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - System groups span low GIDs; regular-user style groups include `users:100` and `foo:1000`.
- **Dependencies:** Must align with `/etc/passwd` GIDs and `/etc/gshadow` group names for consistent NSS/usermod behavior.
- **Integration role:** Provides the visible group membership state that `usermod` may read/modify during lock-related account updates.
- **Risks:** Intentional membership differences vs `/etc/gshadow` can cause surprising outcomes if tools try to reconcile both files automatically.
- **Study notes:** Track whether test assertions expect changes in this file, `/etc/gshadow`, or both when handling locked accounts.

### `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for shadow-utils test coverage.
- **Important symbols/config:**
  - Format: `group:passwd:admins:members`.
  - Many groups use `*` (non-usable group password).
  - `crontab` and `Debian-exim` use `x` here (notable deviation from `*` pattern).
  - Some admin/member assignments differ from `/etc/group` (e.g., `disk:*:foo:`, `tty:*::foo`, `users:*::`).
- **Dependencies:** Name-level correspondence with `/etc/group`; tools under test may need to preserve or update both consistently.
- **Integration role:** Exercises how `usermod` behaves when secure group metadata exists and account locks are involved.
- **Risks:** Divergence from `/etc/group` can expose parser/update edge cases; brittle if test assumes implicit sync semantics.
- **Study notes:** Check whether the test validates strict preservation of non-target group admin/member fields during user lock operations.

### `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/passwd`
- **Purpose:** User identity fixture defining UID/GID, homes, and shells for system and test accounts.
- **Important symbols/config:**
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target-like non-login user.
  - `Debian-exim` also has `/bin/false`; many service users use `/bin/sh`.
  - `root` has standard UID/GID `0:0`.
- **Dependencies:** Must map correctly to group IDs in `/etc/group`; password state is delegated to `/etc/shadow`.
- **Integration role:** Source of account existence and base attributes that `usermod` operates on while shadow lock state changes.
- **Risks:** Any UID/GID mismatch with group files can make membership/primary-group behavior ambiguous in tests.
- **Study notes:** Since password field is `x`, real lock/unlock assertions should focus on `/etc/shadow` transitions, not `/etc/passwd`.

### `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow/config/etc/shadow`
- **Purpose:** Password/aging fixture central to the `locked_shadow` scenario.
- **Important symbols/config:**
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` and `Debian-exim:!:` indicate locked password entries.
  - Most system/service users use `*` (no interactive password).
  - `root` has a real hash (`$1$...`) and normal aging fields (`0:99999:7` policy style).
- **Dependencies:** Must correspond one-to-one with `/etc/passwd` usernames.
- **Integration role:** Primary state under test for lock semantics (`!` marker) when running `usermod` operations.
- **Risks:** Locked-marker handling (`!` vs `*`) is implementation-sensitive; tests can fail if tools normalize differently.
- **Study notes:** Verify whether test expects idempotent behavior on already-locked entries and whether non-target users remain unchanged.

