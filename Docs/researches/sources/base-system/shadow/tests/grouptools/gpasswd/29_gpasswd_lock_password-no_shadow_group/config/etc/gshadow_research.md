# Research: sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/gshadow

Source group: `group-005851-8b27d6b5e5ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` test case focused on password locking when a corresponding shadow-group entry is missing.
- **Important config**:
  - Standard `name:passwd:gid:members` format.
  - Most groups use `x` in password field (delegates real group password data to `/etc/gshadow`).
  - `users:x:100:foo` is notable: it has member `foo` and appears to be the likely target group.
  - Local group `foo:x:1000:` aligns with user `foo` primary GID.
- **Dependencies**:
  - Must be interpreted together with `/etc/gshadow` for group-password semantics.
  - UID/GID relationships must stay coherent with `/etc/passwd`.
- **Integration role**: Provides the non-shadow group map that `gpasswd` reads/updates during the test harness execution.
- **Risks / edge signals**:
  - Intentional mismatch risk: `users` exists here but is absent in `gshadow`, which can trigger fallback/error paths.
  - If test tooling auto-normalizes missing `gshadow` entries, expected behavior may differ by build/options.
- **Study notes**: Track whether `gpasswd` tries to create a missing `gshadow` entry, fails cleanly, or mutates only `/etc/group`.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/gshadow`
- **Purpose**: Shadow-group password/administration fixture paired with `/etc/group`.
- **Important config**:
  - Format: `name:passwd:admins:members`.
  - Mostly `*` (disabled/no group password), with some `x` entries (`crontab`, `Debian-exim`) to exercise parser handling.
  - `foo:*::` exists; **`users` entry is missing**.
- **Dependencies**:
  - Must correspond to `/etc/group` group names for normal operation.
  - Parsed by `gpasswd` for lock/unlock actions.
- **Integration role**: Central file for validating lock-password behavior in shadow-group mode.
- **Risks / edge signals**:
  - Missing `users` shadow entry is the core inconsistency and likely the trigger for this test path.
  - Mixed sentinel values (`*`, `x`) can expose assumptions in code that expects one canonical placeholder.
- **Study notes**: Confirm whether the test asserts exit status, stderr text, and file non-modification when target group has no shadow entry.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/passwd`
- **Purpose**: User-account fixture used to provide valid principals and primary-group mapping.
- **Important config**:
  - Standard `name:passwd:uid:gid:gecos:home:shell`.
  - User `foo:x:1000:1000:::/bin/false` exists; appears in group `users` as supplemental member.
  - Service/system users mirror a Debian-like baseline.
- **Dependencies**:
  - Primary GIDs should match `/etc/group` definitions (e.g., `foo` -> GID 1000).
  - Account existence may matter if test script references usernames in membership checks.
- **Integration role**: Supplies identity context so group operations can run against realistic NSS-style data.
- **Risks / edge signals**:
  - Supplemental membership (`users:...:foo`) with primary group `foo` can hide bugs if code assumes one-to-one membership patterns.
- **Study notes**: Verify whether `gpasswd` behavior under test is independent of user login shell/lock state (`/bin/false`).

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/shadow`
- **Purpose**: User password-aging/lock fixture; mostly orthogonal to group-password logic but required for complete account database state.
- **Important config**:
  - Standard `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; many system accounts use `*`; `Debian-exim` and `foo` use `!` (locked).
- **Dependencies**:
  - Consumed with `/etc/passwd` by shadow tools and library calls.
  - Not the primary target for `gpasswd`, but present to avoid incomplete-environment artifacts.
- **Integration role**: Stabilizes test environment so failures can be attributed to group-shadow handling, not missing user-shadow state.
- **Risks / edge signals**:
  - Legacy-looking hash/aging values are fixture realism, not production guidance.
  - If test harness accidentally touches user-password code paths, locked states (`!`) may influence side behavior.
- **Study notes**: In debugging, treat `/etc/shadow` as control context; expected changes should likely be in group files, not user-shadow entries.

