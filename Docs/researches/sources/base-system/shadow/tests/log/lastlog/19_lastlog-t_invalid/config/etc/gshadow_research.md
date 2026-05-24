# Research: sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/gshadow

Source group: `group-006575-cec7aef34d0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a `lastlog` invalid-case scenario under Shadow test data.
- **Important symbols/configuration:** Standard `name:x:GID:members` format; includes many system groups plus `foo:x:1000:`. Notable memberships include `adm`/`lp`/`users` containing `foo`, and mixed privileged memberships (`sys` has `root`).
- **Dependencies:** Must be interpreted alongside [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/passwd) and [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/gshadow) for consistency checks.
- **Integration role:** Provides group database input for the test harness’s synthetic `/etc` tree.
- **Risks:** Primary-group mapping is incomplete for some passwd users (`GID 1001/1002` absent here), which is likely intentional invalid data but can cause parser/tool divergence depending on strictness.
- **Study notes:** Compare group member lists with `gshadow` member/admin fields; mismatches appear to be part of the negative test surface.

### FILE: `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/gshadow`
- **Purpose:** Companion secure-group fixture for the same invalid `lastlog` test case.
- **Important symbols/configuration:** `group:passwd:admins:members` entries mostly use `*`; some use `x` (`crontab`, `Debian-exim`). Several entries diverge from `/etc/group`, e.g. `tty` has member `foo` here but empty in group; `users` empty here but contains `foo` in group.
- **Dependencies:** Semantically coupled to [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/group).
- **Integration role:** Enables testing of cross-file integrity behavior when group and gshadow are inconsistent.
- **Risks:** Tools may treat `x` in gshadow password field differently; inconsistent membership/admin data can trigger warnings/errors or undefined handling paths.
- **Study notes:** Focus on mismatch cases (`tty`, `disk`, `cdrom`, `users`) as likely intentional invalid vectors.

### FILE: `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/passwd`
- **Purpose:** User account fixture consumed by the invalid `lastlog` test environment.
- **Important symbols/configuration:** Includes system users and regular users `foo`(1000), `bar`(1001), `baz`(1002). `bar`/`baz` primary GIDs (1001/1002) do not exist in `/etc/group`. Shells vary (`/bin/bash`, `/bin/sh`, `/bin/false`).
- **Dependencies:** Coupled with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/shadow) for auth state and with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/group) for group resolution.
- **Integration role:** Drives UID-indexed behaviors relevant to `lastlog` tests, including nontrivial UID range and account mix.
- **Risks:** Missing primary groups for valid passwd entries can break assumptions in account-processing code; test outcomes may depend on whether consumers are strict or tolerant.
- **Study notes:** Check how test logic handles users with missing group definitions versus merely locked passwords.

### FILE: `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/shadow`
- **Purpose:** Password-aging/auth-state fixture matching the passwd user set for this invalid test scenario.
- **Important symbols/configuration:** Root has a real hash; many service users are `*` (non-login), while `bar`, `Debian-exim`, `foo`, `baz` are `!` (locked). Aging fields are populated uniformly (`min=0`, `max=99999`, `warn=7`).
- **Dependencies:** One-to-one username alignment expected with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/config/etc/passwd).
- **Integration role:** Supplies account lock/password state so tests isolate structural invalidities from authentication metadata.
- **Risks:** Mixed lock markers (`*` vs `!`) can exercise different code paths; if a consumer assumes one lock convention, behavior may differ.
- **Study notes:** Verify that invalid-case intent is likely structural (group/passwd inconsistency) rather than shadow-format corruption, since shadow entries are syntactically regular.

