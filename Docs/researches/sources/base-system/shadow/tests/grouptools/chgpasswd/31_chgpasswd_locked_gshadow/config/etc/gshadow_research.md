# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/gshadow

Source group: `group-005739-ebb66606ea59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/group`
- **Purpose**: Test fixture for Unix group database used by `chgpasswd` grouptools test case `31_chgpasswd_locked_gshadow`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd_placeholder:GID:members`.
  - Most entries use `x` placeholder; real group-password state is expected in `gshadow`.
  - Includes realistic system groups plus test actor `foo` (`GID 1000`) and memberships (for example `adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**:
  - Must align with `/etc/gshadow` by group name.
  - GIDs should align with users’ primary GIDs in `/etc/passwd` (notably `foo:1000`, `Debian-exim:102`).
- **Integration role**:
  - Provides baseline group membership and group namespace for `chgpasswd` operations and post-change verification.
- **Risks**:
  - Intentional cross-file membership mismatches (for example `tty`, `users`) can make assertions brittle if a test assumes strict sync between `group` and `gshadow`.
- **Study notes**:
  - Track which memberships are authoritative in this test: `group` vs `gshadow` divergence appears deliberate and likely part of behavior coverage.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/gshadow`
- **Purpose**: Secure group database fixture for the same `chgpasswd` locked-gshadow scenario.
- **Important symbols/config**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most password fields are `*` (locked/no direct group password use).
  - Two entries (`crontab`, `Debian-exim`) use `x` instead of `*`, likely edge-case data.
  - Explicit admin/member lists differ from `/etc/group` in places.
- **Dependencies**:
  - Name-level pairing with `/etc/group`.
  - Consumed by shadow suite tooling that validates/updates group password entries.
- **Integration role**:
  - Central to this case: models “locked” group-password state while still allowing `chgpasswd` behavior to be tested.
- **Risks**:
  - Non-uniform password markers (`*` and `x`) can trigger parser/path differences.
  - Drift from `/etc/group` may hide whether failures are due to lock handling vs data inconsistency.
- **Study notes**:
  - Focus on semantics of `*` and `x` in this suite’s parser, since test name suggests lock-state handling is the target.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/passwd`
- **Purpose**: User account fixture providing UID/GID context for group-related test operations.
- **Important symbols/config**:
  - Standard `/etc/passwd` fields with mostly system users.
  - `foo` test user exists (`UID/GID 1000`, shell `/bin/false`).
  - Includes `Debian-exim` (`UID/GID 102`) matching group fixtures.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Supplementary group checks depend on matching usernames used in `group`/`gshadow`.
- **Integration role**:
  - Supplies identity map required when tools resolve member names and GID relationships during group password updates.
- **Risks**:
  - If a user referenced in group membership is missing here, behavior may vary across tools (ignore/error).
- **Study notes**:
  - `foo` is the key non-system principal spanning all four files; use it as the anchor when tracing expected test effects.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/shadow`
- **Purpose**: Secure user password-aging fixture accompanying `/etc/passwd`.
- **Important symbols/config**:
  - Standard `/etc/shadow` fields with aging values (`lastchg:min:max:warn` etc.).
  - Most system accounts use `*` (locked/unusable password).
  - `Debian-exim` and `foo` use `!` (explicitly locked).
  - `root` has a hash (`$1$...`, MD5-style).
- **Dependencies**:
  - Must match usernames from `/etc/passwd`.
  - Not directly a group file, but often loaded by shared account-management paths in shadow tooling.
- **Integration role**:
  - Creates realistic locked-account environment so group-password tests run against production-like account states.
- **Risks**:
  - Legacy hash style for root and mixed lock markers (`*` vs `!`) may affect behavior in strict parsers or policy checks.
- **Study notes**:
  - For this work item, treat `shadow` as environmental context; the core test signal is still in `group`/`gshadow` lock semantics.

