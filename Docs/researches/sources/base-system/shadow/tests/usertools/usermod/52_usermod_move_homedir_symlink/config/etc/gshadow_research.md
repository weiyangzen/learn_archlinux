# Research: sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/gshadow

Source group: `group-008221-f67613bf1606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/group)
- **Purpose**: Group database fixture for the `usermod` symlink-home move test case.
- **Important symbols/config**:
  - `users:x:100:foo` gives `foo` supplemental membership in `users`.
  - `foo:x:1000:` defines `foo`’s private group (GID 1000), matching `passwd` primary GID.
  - Standard system groups (root/daemon/.../nogroup) provide realistic baseline state.
- **Dependencies**:
  - Group names/GIDs should align with `passwd` GIDs and `gshadow` group entries.
- **Integration role**:
  - Lets test validate whether `usermod` home-move behavior preserves account/group relationships while changing home paths.
- **Risks**:
  - `group` lists `foo` in `users`, but `gshadow` has empty members for `users`; if test logic expects strict `group`/`gshadow` parity, this can be a fragile point.
- **Study notes**:
  - Watch both primary (`foo` group) and supplemental (`users`) memberships when evaluating side effects of `usermod`.

## [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/gshadow)
- **Purpose**: Shadow-group fixture accompanying `group` for secure/admin group metadata.
- **Important symbols/config**:
  - Most entries use `*` (non-usable group password).
  - `crontab` and `Debian-exim` use `x` marker.
  - `foo:*::` exists for the user’s private group.
- **Dependencies**:
  - Must contain corresponding group names from `group`.
- **Integration role**:
  - Ensures `usermod` runs against a realistic environment where both group backends exist.
- **Risks**:
  - Member/admin fields are mostly empty, so tests here are not exercising gshadow membership synchronization deeply.
- **Study notes**:
  - Compare behavior differences when `group` has explicit member lists but `gshadow` is minimal.

## [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/passwd)
- **Purpose**: User account fixture, including target account `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the central test subject.
  - Home dir is explicit (`/home/foo`), enabling verification of move behavior.
  - Shell is `/bin/false`, indicating non-login service-style account in fixture terms.
- **Dependencies**:
  - Username must match `shadow` entry.
  - Primary GID `1000` must exist in `group` as `foo`.
- **Integration role**:
  - `usermod` likely mutates this entry’s home field during the scenario; test can compare before/after.
- **Risks**:
  - If test assumes interactive login semantics, `/bin/false` may hide unrelated behavior.
- **Study notes**:
  - Track only home-path and ownership/move semantics; shell/gecos are mostly control noise here.

## [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/shadow)
- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/config**:
  - `foo:!:` indicates locked password for `foo`.
  - Most system accounts are `*`-locked; root has a hash.
  - Aging fields (`lastchg`, `min`, `max`, `warn`) are populated consistently.
- **Dependencies**:
  - Username set should match `passwd`.
- **Integration role**:
  - Provides complete account backend so `usermod` operations run in normal shadow-enabled mode.
- **Risks**:
  - Locked accounts mean test does not cover login/auth transitions, only metadata operations.
- **Study notes**:
  - For this scenario, `shadow` is mostly a consistency requirement; the key behavioral checks are likely in home directory path/content movement rather than password state.

