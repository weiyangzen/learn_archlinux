# Research: sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group/config/etc/gshadow

Source group: `group-007427-49a1d7493559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for the `30_usermod-l_locked_group` test case. It defines baseline supplementary memberships before `usermod -l` operations are exercised.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - `foo:x:1000:` defines a private group for user `foo` (matches `passwd` UID/GID 1000).
  - `foo` is present in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving the test multiple membership update points.
  - System groups use low GIDs; regular-user space starts around `100+`/`1000`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs.
  - Cross-checked/paired with `gshadow` entries for group security metadata.
- **Integration role**:
  - Input state for shadow `usertools` tests; likely copied into an isolated test root and mutated by `usermod`.
- **Risks**:
  - Drift from `gshadow` membership can create ambiguity about expected behavior.
  - Legacy distro-specific groups may hide assumptions in assertions.
- **Study notes**:
  - Track expected post-rename changes for member lists containing `foo`.
  - Verify whether test expects updates in `group` only or both `group` + `gshadow`.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`, used to validate how account/group rename logic handles protected group metadata.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no direct group password); some use `x` (`crontab`, `Debian-exim`), likely intentional fixture variation.
  - `foo` appears in admin/member fields for `fax`, `cdrom`, and member field for `tty`, `floppy`, etc.
- **Dependencies**:
  - Name and ordering should correspond to `/etc/group`.
  - Membership semantics depend on `group` + `passwd` user identity.
- **Integration role**:
  - Ensures tests cover both visible group membership and secure membership/admin paths during `usermod -l`.
- **Risks**:
  - Notable mismatches vs `group` (for example `tty`, `cdrom`, `users`) can cause tool-dependent behavior.
  - If the test does not normalize both files, rename consistency bugs may be masked.
- **Study notes**:
  - Check whether assertions explicitly include gshadow admin/member rewrites for renamed/locked users.
  - Confirm expected handling of `*` vs `x` password markers in this scenario.

### `config/etc/passwd`
- **Purpose**: User account fixture defining login names, UID/GID mapping, homes, and shells for the `usermod` test.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Target account appears to be `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` shell is `/bin/false` (non-login), consistent with service/test account behavior.
  - System/service accounts mapped to standard low IDs.
- **Dependencies**:
  - Primary GID `1000` maps to `group` entry `foo:x:1000:`.
  - Password state delegated to `shadow`.
- **Integration role**:
  - Principal identity source for `usermod -l` rename operation; downstream files must stay consistent.
- **Risks**:
  - Renaming user without synchronized updates in `group`/`gshadow` can orphan memberships.
  - Non-login shell may influence scripts that assume interactive users.
- **Study notes**:
  - Validate whether test checks only name change or also home/group ownership semantics.
  - Confirm if UID/GID are expected to remain unchanged across rename.

### `config/etc/shadow`
- **Purpose**: Secure password/aging fixture paired with `passwd`, critical for testing rename behavior with locked accounts.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` indicates locked password (key to `locked_group` scenario).
  - `Debian-exim:!:` also locked; many system users use `*` (non-password logins).
  - `root` has an actual hash and standard aging fields.
- **Dependencies**:
  - Username keys must match `passwd`.
  - `usermod -l` should propagate name changes here without altering lock semantics unless explicitly requested.
- **Integration role**:
  - Verifies that renaming a locked user preserves lock marker and aging metadata.
- **Risks**:
  - Incorrect rename could duplicate/drop shadow entry or unlock account unintentionally.
  - Aging fields are old/static fixture values; tests must avoid date-sensitive assumptions.
- **Study notes**:
  - Focus expected assertions on `!` preservation for `foo` after rename.
  - Check for atomic consistency across `passwd` and `shadow` entry names.

