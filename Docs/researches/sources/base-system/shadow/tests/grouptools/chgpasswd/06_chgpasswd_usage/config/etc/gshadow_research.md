# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/gshadow

Source group: `group-005672-56f5e807c48f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for `chgpasswd` usage tests in `shadow` grouptools.
- **Important symbols/configuration**: Standard Debian-style system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`), plus service groups like `crontab:101` and `Debian-exim:102`.
- **Dependencies**: Must stay consistent with:
  - `/etc/passwd` primary GIDs (4th field in passwd entries).
  - `/etc/gshadow` group name set.
- **Integration role**: Provides canonical group database input so test behavior depends on tool logic, not host machine state.
- **Risks**:
  - Name/GID drift against paired fixtures can cause false test failures.
  - Legacy distro-specific entries may hide portability assumptions.
- **Study notes**: Membership lists are empty in this fixture, so tests likely focus on group/password metadata handling rather than member mutation.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for the same test scenario.
- **Important symbols/configuration**:
  - Most entries use `*` (locked/disabled group password).
  - `crontab` and `Debian-exim` use `x`, matching an alternate placeholder style.
  - Admin/member fields are empty (`::`), simplifying scope.
- **Dependencies**: Group names must match `/etc/group` exactly for parser/update operations.
- **Integration role**: Lets tests validate `chgpasswd` interactions with shadowed group credentials rather than plaintext group file only.
- **Risks**:
  - Mixed placeholder markers (`*` vs `x`) may be intentional edge coverage; accidental normalization could reduce test breadth.
  - Missing/extra entries vs `/etc/group` would break consistency assumptions.
- **Study notes**: Useful fixture for checking how tools interpret lock markers and whether updates preserve non-target records.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/passwd`
- **Purpose**: `/etc/passwd` account fixture providing user-to-primary-group mappings for the test environment.
- **Important symbols/configuration**:
  - System/service accounts (`daemon`, `www-data`, `Debian-exim`, etc.) with non-login shells.
  - `Debian-exim` uses `/bin/false`; `nobody` uses UID/GID `65534`.
  - Root and classic Unix service accounts present for realistic baseline.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Usernames must match `/etc/shadow` entries.
- **Integration role**: Supplies account namespace/context so group password operations run against a coherent NSS-style dataset.
- **Risks**:
  - Any user mismatch with `/etc/shadow` can cause auth/account lookup errors in tests.
  - Distro-specific account set may not mirror non-Debian environments.
- **Study notes**: No regular human user accounts are present; fixture is intentionally minimal/system-oriented.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture for account password-aging and lock-state context.
- **Important symbols/configuration**:
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
  - Most service accounts use `*` (disabled password).
  - `Debian-exim` uses `!` (locked).
  - Aging fields are uniform (`lastchg` around `12977/12991`, `min=0`, `max=99999`, `warn=7`).
- **Dependencies**: Username set must align with `/etc/passwd`; semantics may be consumed indirectly by tooling paths shared with `chgpasswd`.
- **Integration role**: Completes a realistic authentication database set used by tests that operate in chroot/fixture-backed account files.
- **Risks**:
  - Legacy MD5 hash format is intentionally weak by modern standards; acceptable for fixture use but should not leak into real configs.
  - Lock marker differences (`*` vs `!`) can affect behavior if code paths distinguish them.
- **Study notes**: Even though this work item is `chgpasswd`-oriented, the shadow fixture helps ensure broader account DB integrity in end-to-end test setup.

