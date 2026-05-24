# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/gshadow

Source group: `group-004761-58372a80618c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/group`
- **Purpose**: Seed `/etc/group` fixture for a chrooted `useradd` test case (`--root` + `-D` scenario) so group database lookups and defaults run against a controlled baseline.
- **Important symbols/config**: Standard Debian-style system groups (`root` GID 0, `users` GID 100, `nogroup` GID 65534) plus service groups (`www-data`, `shadow`, `crontab`, `Debian-exim`). Group password field is uniformly `x` (shadowed group secrets expected in `gshadow`).
- **Dependencies**: Must stay consistent with `gshadow` group names and with `passwd` primary GIDs for account entries.
- **Integration role**: Provides deterministic group namespace and collision surface for `useradd` behavior (default GID selection, name/GID uniqueness checks, group file parsing in alternate root).
- **Risks**: Drift between this file and `gshadow` or `passwd` can cause false failures unrelated to `useradd` logic. Presence/absence of groups like `users` may alter expected defaults across distro policies.
- **Study notes**: Good fixture for testing parsing/order stability and legacy low-numbered GID handling; includes both privileged and service identities.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same chroot test, mirroring `/etc/group` entries.
- **Important symbols/config**: Format is `group:password:admins:members`; almost all entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: One-to-one name alignment with `/etc/group` is required for sane shadow-utils behavior.
- **Integration role**: Ensures `useradd` operations that touch group metadata can execute in a realistic environment where group password data is split out.
- **Risks**: Any mismatch in row set/order/format against `/etc/group` can trigger parser or validation errors that mask the target test intent.
- **Study notes**: Useful for understanding how test fixtures model “group exists but not login-usable via password” semantics.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/passwd`
- **Purpose**: Baseline account database for chrooted `useradd` testing, with common system/service accounts preloaded.
- **Important symbols/config**: Contains canonical identities (`root`, `daemon`, `nobody`) and services (`www-data`, `Debian-exim`), with realistic shells (`/bin/sh`, `/bin/false`) and homes. `x` in password column indicates shadow passwords.
- **Dependencies**: Primary GIDs here must exist in `/etc/group`; account names must align with `/etc/shadow` for password-aging state.
- **Integration role**: Defines existing UID/name space against which `useradd` computes next UID, duplicate checks, and default field population under `--root`.
- **Risks**: UID/GID gaps and distro-specific account set can influence allocator behavior; changing fixture composition may change expected UID outcomes.
- **Study notes**: Includes both login-capable and locked service principals, which is useful when validating that `useradd -D` reads defaults without mutating unrelated entries.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/shadow`
- **Purpose**: Shadow password/aging fixture paired with `passwd` for realistic auth metadata during chrooted user management tests.
- **Important symbols/config**: `root` has an MD5-crypt hash (`$1$...`), most system users are `*` (disabled password), `Debian-exim` is `!` (explicitly locked). Aging fields use typical values (`0:99999:7`).
- **Dependencies**: Must maintain one entry per `passwd` username; parser behavior depends on valid field count and numeric aging positions.
- **Integration role**: Lets tests run `useradd` in an environment where shadow aging defaults and lock markers already exist, preventing fallback paths that occur when `shadow` is missing.
- **Risks**: Stale hash format choices (MD5) are fine for fixtures but may be misleading if interpreted as policy guidance; mismatch with `passwd` entries can break test setup before exercising target logic.
- **Study notes**: Good reference for interpreting lock markers (`*` vs `!`) and for verifying that user creation/default-query code does not rewrite existing shadow aging data unintentionally.

