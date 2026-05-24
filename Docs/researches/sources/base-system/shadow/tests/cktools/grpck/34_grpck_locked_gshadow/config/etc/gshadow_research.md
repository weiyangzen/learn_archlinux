# Research: sources/base-system/shadow/tests/cktools/grpck/34_grpck_locked_gshadow/config/etc/gshadow

Source group: `group-004936-1223b072c34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `grpck` test case `34_grpck_locked_gshadow`; defines canonical group names/GIDs and visible member lists.
- **Important symbols/config**:
  - Standard Debian-like system groups plus test account group `foo:x:1000:`.
  - Membership-bearing groups include `adm`, `lp`, `fax`, `floppy`, `users`.
  - Password field is uniformly `x` (expects shadowed group passwords in `/etc/gshadow`).
- **Dependencies**:
  - Cross-checked against `/etc/gshadow` for membership/admin/password consistency.
  - Usernames in member lists depend on `/etc/passwd` identities (`root`, `foo`).
- **Integration role**:
  - Baseline source of truth for `grpck` consistency checks in this fixture.
- **Risks/edge signals**:
  - Intentional mismatches versus `gshadow` appear present (example: `tty`, `users`, `cdrom`), useful for negative-path validation.
- **Study notes**:
  - Track group-by-group diffs with `gshadow` to infer exactly what this test expects `grpck` to report/fix.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion to `/etc/group`, carrying group password/admin/member metadata for the same test fixture.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most password fields are `*`; `crontab` and `Debian-exim` use `x` (not `*`), likely deliberate in this case.
  - Non-empty admin/member fields include `sys`, `adm`, `tty`, `disk`, `lp`, `fax`, `cdrom`, `floppy`.
- **Dependencies**:
  - Must align with group names from `/etc/group`.
  - Referenced users (`root`, `foo`) must exist in `/etc/passwd`.
- **Integration role**:
  - `grpck` compares this file with `/etc/group` for coherence and validity of referenced accounts.
- **Risks/edge signals**:
  - Multiple asymmetries with `/etc/group` (extra admin/member assignments, missing mirrored members) indicate intentional inconsistency inputs.
- **Study notes**:
  - Focus on whether `grpck` treats admin/member divergence as warnings vs errors in this scenario.

### `config/etc/passwd`
- **Purpose**: User identity fixture backing group/member validation.
- **Important symbols/config**:
  - Contains standard system users and test user `foo` (`uid/gid 1000`, shell `/bin/false`).
  - Includes `root` and service users referenced by groups.
- **Dependencies**:
  - Names must satisfy references from `/etc/group` and `/etc/gshadow`.
- **Integration role**:
  - Provides existence checks for group members/admins during `grpck` processing.
- **Risks/edge signals**:
  - No obvious missing referenced user for `root`/`foo`; this isolates test behavior toward group/gshadow consistency, not unknown-user handling.
- **Study notes**:
  - Useful to confirm failures are not due to nonexistent users.

### `config/etc/shadow`
- **Purpose**: Account password-aging fixture for same environment; mainly supports complete NSS/shadow context.
- **Important symbols/config**:
  - System accounts mostly `*`; `Debian-exim` and `foo` are `!` (locked login); `root` has hash.
  - Common aging tuple `12977:0:99999:7`.
- **Dependencies**:
  - Paired with `/etc/passwd` usernames.
- **Integration role**:
  - Likely peripheral for this `grpck` case (group checker primarily uses group/gshadow/passwd), but keeps fixture realistic and consistent.
- **Risks/edge signals**:
  - Locked user passwords (`!`) do not invalidate group membership references; avoid conflating login lock state with group validity.
- **Study notes**:
  - If test name “locked_gshadow” is interpreted literally, that condition is not directly encoded here; likely encoded elsewhere in test harness/state.

