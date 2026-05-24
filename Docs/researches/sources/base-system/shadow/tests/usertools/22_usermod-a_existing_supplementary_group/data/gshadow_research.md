# Research: sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/data/gshadow

Source group: `group-007397-7cdcb48337c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/data/group`

- **Purpose:** Test fixture for `/etc/group` in a `usermod -a` scenario where user `foo` already belongs to some supplementary groups.
- **Important symbols/configuration:**
  - Standard group format: `name:passwd:GID:members`.
  - `foo` appears in multiple groups (`daemon`, `bin`, `adm`, `lp`, `fax`, `floppy`, `users`) and has its own primary group entry `foo:x:1000:`.
  - Mix of empty and populated member lists exercises parser and membership-update paths.
- **Dependencies:** Read by shadow test harness and shadow tools’ group-file parsing logic (the same code path `usermod` uses for group membership updates).
- **Integration role:** Baseline state before the test operation; likely used to verify append behavior (`-a`) does not break existing supplementary memberships.
- **Risks:**
  - Membership/state can become ambiguous if paired `gshadow` data is inconsistent.
  - If test assertions are weak, pre-existing membership may hide duplicate-handling bugs.
- **Study notes:** Compare this file with expected post-run outputs to confirm whether target group membership is preserved, appended once, and not reordered unexpectedly.

### FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/data/gshadow`

- **Purpose:** Companion `/etc/gshadow` fixture for the same test, providing secure-group metadata and member/admin lists.
- **Important symbols/configuration:**
  - Format: `name:passwd:admins:members`.
  - Mostly locked passwords (`*`), with some `x` entries (`crontab`, `Debian-exim`), and targeted member/admin population (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`).
  - Notably, some membership differs from `group` (for example `tty`/`users`), which can stress sync/reconciliation behavior.
- **Dependencies:** Parsed by shadow suite routines that keep `/etc/group` and `/etc/gshadow` coherent during user/group modification.
- **Integration role:** Defines authoritative secure-group side for membership/admin state during `usermod` test execution.
- **Risks:**
  - Divergence from `group` can create nondeterministic expectations unless test explicitly validates conflict handling.
  - Admin/member field semantics can expose edge bugs if tool updates only one of the two files.
- **Study notes:** Validate whether test expects strict synchronization or tolerates pre-existing mismatch; inspect expected artifacts for exact `gshadow` update policy (member-only vs member+admin adjustments).

