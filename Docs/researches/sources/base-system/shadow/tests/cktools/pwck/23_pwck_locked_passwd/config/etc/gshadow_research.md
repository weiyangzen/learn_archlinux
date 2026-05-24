# Research: sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config/etc/gshadow

Source group: `group-004999-98ee7328dd6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config/etc/group`
- **Purpose:** Group database fixture for `pwck` test case `23_pwck_locked_passwd`; defines canonical group names, GIDs, and member lists.
- **Important symbols/config:**
  - Format: `name:x:GID:members`.
  - `x` indicates group password is stored in `gshadow`.
  - Mixed system and local entries, including `foo:x:1000:` and membership references to `foo` in several groups.
- **Dependencies:** Must align with `passwd` (user existence / primary GIDs) and `gshadow` (group-level secure fields and membership/admin parity).
- **Integration role:** Provides one side of cross-file consistency checks that `pwck`/related account tools validate.
- **Risks/edge points:**
  - Membership parity issues vs `gshadow` can trigger diagnostics.
  - Large system-group set increases chance of intentional inconsistency in test fixtures.
- **Study notes:** Compare member lists directly with `gshadow` for the same group names; this fixture appears designed to include mismatches.

### `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` for validation behavior.
- **Important symbols/config:**
  - Format: `name:passwd:admins:members`.
  - `*` means non-usable/locked group password; `x` appears for `crontab` and `Debian-exim`.
  - Contains explicit admin/member assignments (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies:** Must map one-to-one with `group` entries and typically mirror member/admin semantics.
- **Integration role:** Exercises checker logic around gshadow presence/fields and synchronization with `group`.
- **Risks/edge points:**
  - Clear mismatches vs `group` (for example `tty` member differences, `users` differences) may intentionally trigger warnings.
  - Mixed password markers (`*` vs `x`) can be interpreted differently by tooling.
- **Study notes:** For this test family, isolate whether failures are from lock semantics (`*`/`!`) or from group/gshadow membership drift.

### `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config/etc/passwd`
- **Purpose:** Account identity fixture for `pwck`; defines usernames, UIDs/GIDs, homes, and shells.
- **Important symbols/config:**
  - Format: `name:x:UID:GID:GECOS:home:shell`.
  - `x` indicates password hash resides in `shadow`.
  - `foo` and `Debian-exim` use `/bin/false` shells (non-login style accounts).
- **Dependencies:** Cross-referenced by `shadow` (same usernames) and `group` (primary GID/group name consistency).
- **Integration role:** Supplies account-side records checked against shadow lock state and metadata consistency.
- **Risks/edge points:**
  - Missing username parity with `shadow` would be a hard consistency error.
  - Non-login shells are normal for service/test users but may affect tool expectations in some checks.
- **Study notes:** Focus on `foo` (UID/GID 1000) since it is present across all four files and likely central to this scenario.

### `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/config/etc/shadow`
- **Purpose:** Password/aging fixture central to the “locked passwd” scenario.
- **Important symbols/config:**
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `!` (for `Debian-exim`, `foo`) indicates locked password entries.
  - `*` for many system accounts indicates no usable password.
  - `root` has a real hash (`$1$...`, MD5-crypt style) and standard aging fields.
- **Dependencies:** Must align username-for-username with `passwd`; lock semantics are interpreted by `pwck`.
- **Integration role:** Primary source for verifying locked-account handling and shadow field validity.
- **Risks/edge points:**
  - Distinguishing `!` vs `*` behavior is tool-implementation sensitive and likely under test here.
  - Aging values are old/static fixture data; tests should treat as deterministic input, not real policy.
- **Study notes:** This file is the key signal for the test name; analyze expected diagnostics around locked entries (`!`) first, then separate out unrelated consistency noise from group/gshadow mismatches.

