# Research: sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/gshadow

Source group: `group-007355-a75fc22a5ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/group`
- **Purpose:** Group database fixture for a `usermod` test case focused on home-directory move behavior when the home path is `/dev/null`.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, etc.) plus `foo:x:1000:`.
  - `users:x:100:foo` makes `foo` a supplemental member of `users`.
- **Dependencies:** Must stay coherent with `passwd`/`gshadow` entries (notably GID `1000` for `foo` and group names present in `gshadow`).
- **Integration role:** Provides group-resolution context during tool execution (`usermod`, NSS lookups) in the test sandbox.
- **Risks:** Inconsistency between `group` and `gshadow` membership/admin fields can change edge-case behavior; fixture drift can make test outcomes ambiguous.
- **Study notes:** Presence of both a primary group `foo` and supplemental `users` membership suggests test wants realistic account state, not a minimal single-group user.

### `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/gshadow`
- **Purpose:** Secure-group metadata companion to `etc/group` for the same test fixture.
- **Important symbols/config:**
  - Most entries are `*` (locked/no group password).
  - `crontab:x::` and `Debian-exim:x::` use `x`, indicating shadowed group password handling.
  - `foo:*::` exists for group consistency.
- **Dependencies:** Name/GID alignment is expected with `etc/group`; shadow suite tools may validate both files together.
- **Integration role:** Ensures `usermod` runs in an environment that includes both classic and shadow group files.
- **Risks:** Missing or mismatched group lines vs `etc/group` can trigger parser/consistency failures unrelated to home-move logic.
- **Study notes:** No explicit member lists here; membership is carried in `etc/group`, which is normal for many fixtures.

### `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/passwd`
- **Purpose:** Primary account fixture; contains the key test subject user `foo`.
- **Important symbols/config:**
  - `foo:x:1000:1000::/dev/null:/bin/false` is the focal line.
  - Home directory is intentionally `/dev/null` (non-directory special file).
  - Shell `/bin/false` keeps account non-interactive.
- **Dependencies:** Must match `etc/group` (`foo` GID 1000 group exists) and `etc/shadow` (`foo` password state exists).
- **Integration role:** Drives `usermod` home-path parsing and move logic under edge input (`/dev/null`).
- **Risks:** If tooling naively treats home as a normal path, it may attempt invalid filesystem operations on `/dev/null`; test likely guards against this.
- **Study notes:** This fixture is intentionally Debian-like baseline users plus one crafted edge-case user.

### `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null/config/etc/shadow`
- **Purpose:** Password-aging/auth state fixture for accounts listed in `passwd`.
- **Important symbols/config:**
  - `foo:!:` indicates locked password for `foo`.
  - `Debian-exim:!:` similarly locked.
  - Root has a hash; most system accounts use `*`.
- **Dependencies:** One-to-one username consistency with `etc/passwd` is required by shadow utilities.
- **Integration role:** Provides complete account metadata so test exercises `usermod` in a realistic shadow-enabled environment, not a partial mock.
- **Risks:** Username mismatch or missing shadow entries can fail early and mask the `/dev/null` home-move behavior being tested.
- **Study notes:** Password state is likely incidental here; key value is completeness/validity of account databases so the home-move edge case is isolated.

