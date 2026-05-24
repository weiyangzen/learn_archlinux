# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/config/etc/gshadow

Source group: `group-007619-c1836913d6e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for the `chpasswd-PAM/19_chpasswd_password_SHA256` test environment.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:GID:members`; mostly system groups with fixed low GIDs plus `users` (100), `nogroup` (65534), and service groups (`crontab`, `Debian-exim`).
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides deterministic identity/group resolution for PAM + `chpasswd` test execution, likely inside an isolated rootfs/chroot fixture.
- **Risks**: Any GID/name mismatch against `passwd`/`gshadow` can cause account/group resolution failures and false negatives in password-management tests.
- **Study notes**: No supplemental members are listed, so test behavior focuses on password/account state rather than group membership complexity.

### `config/etc/gshadow`
- **Purpose**: Shadowed group-password/admin metadata companion to `/etc/group`.
- **Important symbols/config**: Format `name:passwd:admins:members`; almost all groups use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Group names must match `/etc/group` exactly; group tooling expects both files to stay synchronized.
- **Integration role**: Ensures PAM/shadow stack sees realistic group-shadow state during account/password operations.
- **Risks**: Divergence from `/etc/group` can break `grpck`-style consistency checks and contaminate unrelated test outcomes.
- **Study notes**: Empty admin/member fields indicate this fixture is minimal and not exercising group-admin delegation paths.

### `config/etc/passwd`
- **Purpose**: Account identity fixture for system and service users in the test root.
- **Important symbols/config**: Format `user:x:UID:GID:GECOS:home:shell`; includes core users (`root`, `daemon`, etc.), `nobody`, and `Debian-exim` with `/bin/false`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames must exist in `/etc/shadow` for password-aging/auth fields.
- **Integration role**: Supplies account records that `chpasswd` targets and that PAM/NSS resolve during password update tests.
- **Risks**: Missing user-shadow pairs or invalid shells/homes can fail auth/account phases and mask password-hash-specific behavior.
- **Study notes**: Password field is `x` for shadow delegation, confirming the test expects shadow-based password storage.

### `config/etc/shadow`
- **Purpose**: Password hash and aging-policy fixture used by PAM-aware password updates.
- **Important symbols/config**: Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system accounts are locked (`*`), `Debian-exim` is disabled (`!`), and `root` has a preexisting hash `$1$...` (MD5-style prefix) with aging values.
- **Dependencies**: Usernames must match `/etc/passwd`; hashing behavior depends on PAM stack configuration invoked by `chpasswd`.
- **Integration role**: Baseline before `chpasswd` mutation; test likely validates resulting hash algorithm/state after update (given directory name references `SHA256`).
- **Risks**: If PAM hash policy differs from test expectation, output hash prefix/format can drift; legacy MD5-style seed state may confuse interpretation if test assumes SHA-256 from initial state.
- **Study notes**: The key verification point for this scenario is likely post-run hash transformation in this file, not the initial locked service accounts.

