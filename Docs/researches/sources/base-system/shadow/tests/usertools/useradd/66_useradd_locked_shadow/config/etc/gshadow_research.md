# Research: sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/gshadow

Source group: `group-007958-d1f400681223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` test scenario (`66_useradd_locked_shadow`), defining pre-existing system groups and GID assignments.
- **Important symbols/config**
  - Format: `name:passwd_placeholder:GID:members`.
  - Mostly `x` in field 2 (shadowed group passwords expected in `/etc/gshadow`).
  - Notable groups: `users` (GID 100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
- **Dependencies**
  - Must stay consistent with `/etc/gshadow` group names.
  - GIDs should match primary/secondary group use in `/etc/passwd`.
- **Integration role**: Input state consumed by shadow-utils `useradd` test harness; validates behavior against an existing Debian-like system-group landscape.
- **Risks**
  - Any name/GID drift vs `gshadow` can cause parsing or group-resolution failures.
  - Member lists are sparse; tests relying on membership side effects may miss edge cases.
- **Study notes**
  - Compare this with expected post-test `group` output to isolate whether `useradd` mutates group DBs in this case.

### `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture controlling secure group password/admin/member metadata for the same test.
- **Important symbols/config**
  - Format: `name:passwd:admins:members`.
  - Most groups use `*` (non-usable/locked group password).
  - `crontab:x::` and `Debian-exim:x::` are notable exceptions to the prevailing `*` pattern.
- **Dependencies**
  - One-to-one group-name alignment with `/etc/group` is required.
  - Interpreted by shadow-utils tooling when group shadowing is enabled.
- **Integration role**: Ensures `useradd` runs with a realistic shadow-group backend, including mixed password markers.
- **Risks**
  - Mixed markers (`*` vs `x`) can expose parser/logic differences across implementations.
  - Empty admin/member fields mean admin delegation paths are not exercised.
- **Study notes**
  - Verify test intent around `x` entries; they look intentionally irregular relative to the rest of the fixture.

### `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` account database used before invoking `useradd`.
- **Important symbols/config**
  - Format: `user:pw_placeholder:UID:GID:GECOS:home:shell`.
  - Contains only root + service/system accounts (no normal interactive users).
  - Uses `x` placeholders, implying actual password state is in `/etc/shadow`.
- **Dependencies**
  - UID/GID pairs depend on `/etc/group` definitions.
  - Username set must align with `/etc/shadow`.
- **Integration role**: Provides deterministic pre-existing UID/GID namespace and account population for the test.
- **Risks**
  - If new-user allocation logic depends on existing “regular user” ranges, this sparse/system-only set may affect boundary behavior.
  - Any mismatch with `/etc/shadow` usernames can break account resolution.
- **Study notes**
  - Useful for checking `useradd` defaults: UID selection, home/shell defaults, and collision handling.

### `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/shadow`
- **Purpose**: Secure password-aging fixture for accounts in the test environment.
- **Important symbols/config**
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-style).
  - Most service users use `*` (locked/unusable); `Debian-exim` uses `!` (explicitly locked).
  - Aging defaults are mostly `0:99999:7`.
- **Dependencies**
  - Must match usernames in `/etc/passwd`.
  - Consumed directly by shadow-utils when creating/modifying users.
- **Integration role**: Critical for this case’s “locked shadow” behavior, since lock markers in field 2 drive login/password semantics.
- **Risks**
  - Different lock markers (`*` vs `!`) may trigger different code paths.
  - Legacy MD5 hash for `root` is weak cryptographically (fine for fixture realism, but notable).
- **Study notes**
  - For this test, focus on what `useradd` writes for the new account’s shadow password field and whether it preserves existing lock-marker conventions.

