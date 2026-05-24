# Research: sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/gshadow

Source group: `group-005404-f5ab1c142898`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a failure-oriented `newusers` test case.
- **Important configuration**: Standard system groups with fixed GIDs; several explicit memberships for `foo` and `root` (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `/etc/gshadow` for group membership/admin semantics and with `/etc/passwd` for referenced usernames.
- **Integration role**: Input state consumed by shadow utilities under test; likely mounted/copied into an isolated test root.
- **Risks**: Contains member `foo` even though `foo` is absent from provided `/etc/passwd`; this cross-file inconsistency is likely intentional for failure-path coverage.
- **Study notes**: Compare member lists against `/etc/gshadow` carefully; several groups differ between the two files.

### FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture (`group:passwd:admins:members`) paired with the `group` file.
- **Important configuration**: Most entries use `*` (locked group password field). `crontab` and `Debian-exim` use `x`. Some groups include explicit admins/members (for example `fax`, `cdrom`, `sys`, `adm`).
- **Dependencies**: Should be structurally synchronized with `/etc/group` group names; semantics depend on shadow’s parser for admin/member fields.
- **Integration role**: Lets the test exercise behavior when `newusers` interacts with both classic and shadow group databases.
- **Risks**: Membership/admin mismatches vs `/etc/group` (for example `tty`, `users`, `fax`, `cdrom`) can trigger sync/validation failures; likely deliberate in this `failures` fixture.
- **Study notes**: Treat mismatches as test signal, not data corruption, unless test intent proves otherwise.

### FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/passwd`
- **Purpose**: Baseline account database fixture for system users.
- **Important configuration**: Debian-like system accounts and UIDs/GIDs; shells mostly `/bin/sh`, `root` uses `/bin/bash`, `Debian-exim` uses `/bin/false`.
- **Dependencies**: Must match `/etc/shadow` by username and account ordering expectations; primary GIDs map into `/etc/group`.
- **Integration role**: Primary identity source read/updated by `newusers` during test execution.
- **Risks**: No `foo` user exists despite `foo` appearing in group/gshadow memberships, creating intentional referential tension for failure testing.
- **Study notes**: Validate one-to-one username coverage with `/etc/shadow`; this file appears internally consistent on UID/GID format.

### FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/shadow`
- **Purpose**: Password/aging fixture corresponding to `/etc/passwd`.
- **Important configuration**: Root has an MD5-style hash (`$1$...`); many system accounts use `*`; `Debian-exim` uses `!` (locked). Aging fields use day counts like `12977`/`12991`.
- **Dependencies**: Username keys must exactly match `/etc/passwd`; shadow tools enforce field parsing and aging semantics.
- **Integration role**: Enables failure-path testing that depends on password-state and last-change metadata during `newusers` operations.
- **Risks**: Legacy hash format for root and mixed lock markers (`*` vs `!`) may be relevant to strict validation logic.
- **Study notes**: Path name includes `time_0`; exact temporal behavior is not visible here, but aging fields are nonzero, so time-related assertions are likely driven by test harness logic outside these files.

