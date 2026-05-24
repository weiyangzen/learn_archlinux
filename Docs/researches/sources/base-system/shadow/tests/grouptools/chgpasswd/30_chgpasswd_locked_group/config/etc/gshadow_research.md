# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/gshadow

Source group: `group-005735-44eb6d90e3f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for a `chgpasswd` test case; defines group names, GIDs, and visible member lists.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `sudo`, etc.), test principal `foo` (group `foo:x:1000:`), and multiple `foo` memberships (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Paired with `/etc/gshadow` for secure group metadata; user names referenced here must exist in `/etc/passwd`.
- **Integration role:** Input state for group-password/group-membership operations in `grouptools/chgpasswd`; this file supplies public group structure while sensitive group password state lives in `gshadow`.
- **Risks:** Deliberate or accidental drift versus `gshadow` member/admin fields can trigger integrity-check behavior (`grpck`) and can affect expected test outcomes.
- **Study notes:** Second field is uniformly `x` (shadowed password model), so password-lock semantics are expected to be exercised primarily via `gshadow`, not this file.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/gshadow)
- **Purpose:** Secure group database fixture (`/etc/gshadow`) for the same test; carries group password/auth fields plus group admins/members.
- **Important symbols/configuration:** Most groups use `*` in the password field (non-usable/locked style value). `crontab` and `Debian-exim` use `x` instead of `*`, creating intentional heterogeneity. Admin/member examples: `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies:** Must correspond 1:1 with `/etc/group` group names; user identifiers referenced (`root`, `foo`) must exist in `/etc/passwd`.
- **Integration role:** Core file for a “locked group” scenario (inferred from directory name `30_chgpasswd_locked_group`), where `chgpasswd` behavior is likely validated against locked/non-usable group password entries.
- **Risks:** Visible inconsistencies with `/etc/group` memberships (for example `tty`, `users`) may be intentional for edge coverage but can confound debugging if not recognized as fixture design.
- **Study notes:** Focus on second field transitions and whether test assertions distinguish `*` vs `x` handling when `chgpasswd` updates group credentials.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/passwd)
- **Purpose:** Account identity fixture (`/etc/passwd`) providing UID/GID mappings and shells/home paths used by the group fixtures.
- **Important symbols/configuration:** `root` is interactive (`/bin/bash`); many service users are non-interactive (`/bin/sh` or `/bin/false`); test user `foo` is `uid/gid 1000` with `/bin/false`.
- **Dependencies:** Must align with `/etc/shadow` for password state and with `/etc/group`/`/etc/gshadow` for group membership references.
- **Integration role:** Supplies canonical user existence so group tools can resolve member/admin names during `chgpasswd`-related operations.
- **Risks:** If UID/GID or usernames drift from group files, tests may fail for resolution/integrity reasons unrelated to the locked-group behavior under test.
- **Study notes:** `foo` being non-login (`/bin/false`) suggests fixture emphasis is account metadata consistency, not interactive auth flows.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/30_chgpasswd_locked_group/config/etc/shadow)
- **Purpose:** Secure user password/aging fixture (`/etc/shadow`) paired with `/etc/passwd`.
- **Important symbols/configuration:** `root` has a real hash; most system users use `*`; `Debian-exim` and `foo` use `!`; aging fields are largely uniform (`0:99999:7` pattern).
- **Dependencies:** Username parity with `/etc/passwd` is required; while `chgpasswd` here is group-tool focused, user auth DB consistency is still part of fixture validity.
- **Integration role:** Establishes a coherent NSS/auth environment for the test harness so failures can be attributed to group-password logic rather than broken user DB state.
- **Risks:** Mixed lock markers (`*` vs `!`) can produce different semantics across tools; if assertions assume one lock encoding, portability across environments/tool versions can be fragile.
- **Study notes:** This file appears mostly supportive/contextual for the group test, but it is still important when diagnosing unexpected tool behavior in integrated account/group checks.

