# Research: sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/gshadow

Source group: `group-004715-3a00083c0d6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `grpunconv` chroot test. Every group currently uses `x` in the password field, indicating indirection to `/etc/gshadow`.
- **Important symbols/config**:
  - Format: `group_name:passwd_field:gid:members`.
  - Broad Debian-style system group set (`root`, `daemon`, `sudo`, `nogroup`, `Debian-exim`, etc.).
  - No explicit member lists (all trailing member fields empty).
- **Dependencies**:
  - Must align with `/etc/gshadow` by group name and GID semantics.
  - GID values should match primary GIDs referenced in `/etc/passwd`.
- **Integration role**:
  - Acts as the pre-conversion input state for `grpunconv` (where password truth is expected in `gshadow`).
- **Risks**:
  - If group name ordering or presence diverges from `gshadow`, conversion behavior may fail or become ambiguous.
  - Empty member lists mean this fixture does not exercise membership merge edge cases.
- **Study notes**:
  - Key test signal is that `group` has placeholder `x` values before conversion.

### FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/gshadow`
- **Purpose**: Shadow-group credential source for the same fixture; this is the data `grpunconv` should materialize back into `/etc/group` password fields.
- **Important symbols/config**:
  - Format: `group_name:encrypted_passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `users` has an MD5-crypt hash (`$1$...`), giving a concrete non-placeholder password case.
  - `crontab` and `Debian-exim` use `x` here, which is unusual and useful as edge input.
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group`.
  - Semantic coupling to `grpunconv` parser/rewriter rules for `*`, `x`, and hashed values.
- **Integration role**:
  - Primary authoritative password store before unshadowing.
- **Risks**:
  - Mixed password markers (`*`, `x`, hash) can expose parser assumptions.
  - MD5 hash is legacy; acceptable for fixture realism but weak cryptographically.
- **Study notes**:
  - Focus on how `grpunconv` maps each marker back into `/etc/group` and whether it preserves exact tokens.

### FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/passwd`
- **Purpose**: User account fixture providing UID/GID/account context for the chroot test environment.
- **Important symbols/config**:
  - Format: `user:passwd:uid:gid:gecos:home:shell`.
  - Uses `x` in password field (delegation to `/etc/shadow`).
  - Mostly system/service accounts; includes `root`, `nobody`, `Debian-exim`.
- **Dependencies**:
  - Primary GIDs reference groups declared in `/etc/group`.
  - Usernames should align with `/etc/shadow` entries.
- **Integration role**:
  - Not the direct `grpunconv` target, but necessary for coherent NSS/account database state inside chroot.
- **Risks**:
  - Any UID/GID mismatch with group/shadow fixtures could create unrelated test failures.
- **Study notes**:
  - This file stabilizes environment realism so group-conversion tests run in a plausible base-system context.

### FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture backing `/etc/passwd` for the test root.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`); most system users are locked with `*`; `Debian-exim` uses `!`.
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**:
  - Username parity with `/etc/passwd`.
  - PAM/login tooling expectations for lock markers and aging fields.
- **Integration role**:
  - Peripheral to `grpunconv`, but part of complete auth database fixture for chrooted command execution.
- **Risks**:
  - Legacy hash scheme and old day counters are fine for deterministic tests but not modern security posture.
- **Study notes**:
  - Presence of both `*` and `!` lock markers is useful for broader parser compatibility in shadow-utils test environments.

