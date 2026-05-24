# Research: sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/gshadow

Source group: `group-007415-fb9cb23f60c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose**: Primary Unix group database fixture for the `27_usermod-G_locked_gshadow` test case. Defines baseline group IDs and member lists before `usermod -G` behavior is exercised.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:gid:members`.
  - `x` in password field implies shadowed group passwords (actual group password state lives in `gshadow`).
  - Test user `foo` appears in several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`) and has a private group `foo:x:1000:`.
- **Dependencies**:
  - Must stay consistent with [`config/etc/gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/gshadow ) for membership/administration semantics.
  - Usernames must exist in [`config/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/passwd ).
- **Integration role**: Input state for group membership mutation by `usermod`; expected post-operation diffs likely validated against both `group` and `gshadow`.
- **Risks/edge cases**:
  - Intentional `group`/`gshadow` membership mismatches can mask regressions if assertions are weak.
  - Mixed legacy/system groups plus user group can produce ordering-sensitive outputs.
- **Study notes**: Track `foo` across all files and verify whether `usermod -G` updates only `group`, only `gshadow`, or both when shadow-group locking is present.

### FILE: `config/etc/gshadow`
- **Purpose**: Shadow group database fixture paired with `group`, designed to test behavior when group password/admin/member data is protected or locked.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - `*` commonly denotes no valid group password; `x` entries (e.g., `crontab`, `Debian-exim`) are notable exceptions in this fixture.
  - `foo` appears as admin/member in selected groups (`tty`, `fax`, `cdrom`) and as member in others (`adm`, `lp`, `floppy`), intentionally not identical to `group`.
- **Dependencies**:
  - Semantically coupled with [`config/etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/group ).
  - Username references depend on [`config/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/passwd ).
- **Integration role**: Exercises `usermod` handling of shadow group state when changing supplemental groups, especially under “locked gshadow” conditions implied by test name.
- **Risks/edge cases**:
  - Divergent membership between `group` and `gshadow` can trigger tool-specific reconciliation logic.
  - Presence of both `*` and `x` password markers may expose parser/normalization assumptions.
- **Study notes**: Focus on whether the test expects preservation or normalization of `admins` and `members` fields when `-G` runs.

### FILE: `config/etc/passwd`
- **Purpose**: Account identity fixture providing UID/GID mapping and shells for system and test users.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` defines the target user for supplemental group edits.
  - Many system accounts map to standard low UIDs/GIDs; `Debian-exim` and `foo` have non-login shells (`/bin/false`).
- **Dependencies**:
  - Primary groups (`gid` field) should exist in [`config/etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/group ).
  - Password state is delegated to [`config/etc/shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/shadow ).
- **Integration role**: Provides canonical user records consumed by `usermod`; `foo`’s identity anchors all membership assertions.
- **Risks/edge cases**:
  - If UID/GID assumptions differ across test harness code, assertions may fail unrelated to group logic.
  - Non-login shells can hide accidental auth-path dependencies in tooling.
- **Study notes**: Confirm test only targets group membership changes, not primary GID or shell/home mutations.

### FILE: `config/etc/shadow`
- **Purpose**: Shadow password fixture controlling account lock/password-aging state during user/group tool tests.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system accounts use `*` (no login password); `Debian-exim` and `foo` use `!` (locked).
  - `root` has a real hash (`$1$...`) and aging metadata.
- **Dependencies**:
  - Username set must match [`config/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/config/etc/passwd ).
- **Integration role**: Ensures account lock state is defined while `usermod -G` test runs, guarding against side effects from authentication/account-status code paths.
- **Risks/edge cases**:
  - Tools that incorrectly couple group editing with password-lock checks may behave differently for `foo:!`.
  - Aging fields are mostly uniform; bugs tied to non-uniform dates may not be covered here.
- **Study notes**: Verify expected test behavior does not depend on unlocking `foo`; lock marker should remain unchanged after group operations.

