# Research: sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config/etc/gshadow

Source group: `group-005011-ec8e7931067c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config/etc/group`
- **Purpose:** Synthetic `/etc/group` fixture for a `pwck` test case (`27_pwck_usage_3_files`), representing baseline group database content.
- **Important symbols/config:**
  - Standard `name:passwd:gid:members` format.
  - Mix of system groups (`0-102`) and one local group `foo:x:1000:`.
  - Explicit memberships for `foo` and `root` in selected groups (`adm`, `lp`, `users`, etc.).
- **Dependencies:** Must be interpreted alongside `passwd` (user existence, primary GID mapping) and `gshadow` (group security/admin/member mirror).
- **Integration role:** Provides canonical group IDs/names used by user entries in `passwd`; also acts as comparison target for `gshadow` consistency checks.
- **Risks/interesting inconsistencies:**
  - Some member lists diverge from `gshadow` (`tty`, `users`, etc.), likely intentional for checker diagnostics.
  - Contains groups with no matching user primary GID usage in this fixture, which is normal but useful for edge-case coverage.
- **Study notes:** Focus on where `group` member lists differ from `gshadow` member/admin lists; these are likely the assertion points for this test.

### `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config/etc/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture to validate shadow-group consistency behavior in the same test scenario.
- **Important symbols/config:**
  - `name:password:admins:members` format.
  - Most entries use `*` (non-usable group password), while `crontab` and `Debian-exim` use `x`.
  - Includes admin/member assignments for `foo` in some groups (`disk`, `fax`, `cdrom`, `floppy`).
- **Dependencies:** Must align with `group` by group name and membership semantics; references users that should exist in `passwd`.
- **Integration role:** Enables tests that detect/handle mismatches between public group DB (`group`) and shadow group DB (`gshadow`).
- **Risks/interesting inconsistencies:**
  - Membership/admin differences vs `group` (for example `tty`, `users`, `disk`, `cdrom`) are likely deliberate fault-injection.
  - Password field heterogeneity (`*` vs `x`) may exercise parser/validation branches.
- **Study notes:** Compare line-by-line with `group`; classify each difference as member mismatch vs admin-only metadata difference.

### `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config/etc/passwd`
- **Purpose:** Fixture `/etc/passwd` user database for the test case, including system and one local user (`foo`).
- **Important symbols/config:**
  - Standard `name:x:uid:gid:gecos:home:shell`.
  - Service/system accounts plus `foo:x:1000:1000::/home/foo:/bin/false`.
  - Login-disabled style shells for service/local accounts (`/bin/false`).
- **Dependencies:** Cross-checked against `shadow` (same usernames, password-aging fields) and `group` (GID existence).
- **Integration role:** Core identity table for `pwck`; likely one of the primary files passed to the checker in this “3 files” usage test.
- **Risks/interesting inconsistencies:**
  - No obvious missing `shadow` counterpart in provided data.
  - Several accounts have non-login shells and empty gecos/home variants, useful for compatibility/validation coverage.
- **Study notes:** Validate name parity with `shadow`; verify each `gid` exists in `group` (it does in this fixture).

### `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config/etc/shadow`
- **Purpose:** Fixture `/etc/shadow` password-aging/authentication data paired with `passwd`.
- **Important symbols/config:**
  - Standard `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`); most others use `*` or `!` (disabled/locked auth states).
  - Uniform aging policy pattern (`0:99999:7`) across entries.
- **Dependencies:** Must remain username-synchronized with `passwd`; semantics depend on account state and shell in `passwd`.
- **Integration role:** Supplies secure credential fields for `pwck` consistency checks and account-state validation paths.
- **Risks/interesting inconsistencies:**
  - Legacy MD5 hash format for `root` is weak by modern standards, but likely intentional in a historical compatibility test fixture.
  - Mixed lock markers (`*` and `!`) can expose differences in tool interpretation.
- **Study notes:** Main check is strict username parity with `passwd` and parsability of aging fields; this fixture appears structurally consistent.

