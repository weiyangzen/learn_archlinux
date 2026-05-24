# Research: sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/gshadow

Source group: `group-004668-e03ce76237be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a chrooted `shadow` test case (`chpasswd`, `root_nopam` scenario).
- **Important symbols/config**: Standard `name:x:GID:members` format; mostly empty member lists; includes system groups (`root`, `daemon`, etc.), admin groups (`sudo`), and service groups (`www-data`, `Debian-exim`).
- **Dependencies**: Must stay aligned with `/etc/gshadow` (same group names) and `/etc/passwd` primary GIDs for existing users.
- **Integration role**: Provides deterministic group database for account/password update behavior under test.
- **Risks**: Drift vs paired files can cause NSS/account-tool failures in test; Debian-specific group set may reduce portability across non-Debian baselines.
- **Study notes**: Presence of both low system GIDs and higher service GIDs suggests this fixture models a realistic distro image, not a minimal synthetic file.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/gshadow`

- **Purpose**: Secure group metadata counterpart to `group` in the same chroot fixture.
- **Important symbols/config**: `group:password:admins:members`; mostly `*` (no valid group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Should mirror `/etc/group` entries 1:1 by name; tooling expects consistency between these files.
- **Integration role**: Ensures group-auth/admin semantics are present when `chpasswd` or related shadow utilities read/update account databases.
- **Risks**: Any missing/extra group relative to `/etc/group` can break test assumptions; mixed `*`/`x` conventions may hide parser edge cases if not intentional.
- **Study notes**: Fixture appears to prioritize account structure realism over active group-password usage.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/passwd`

- **Purpose**: User account identity map for the chroot test environment.
- **Important symbols/config**: `user:x:UID:GID:gecos:home:shell`; `x` indicates shadowed passwords; service/system users mostly `/bin/sh` or non-login shell (`/bin/false` for `Debian-exim`).
- **Dependencies**: Usernames and UIDs must align with `/etc/shadow`; GIDs should exist in `/etc/group`.
- **Integration role**: Defines which accounts exist before `chpasswd` runs and how root/service accounts are represented.
- **Risks**: Inconsistencies with `shadow` or `group` can produce false negatives in tests; shell/home choices can influence side effects in broader integration tests.
- **Study notes**: `root` is present with normal login shell; many daemon accounts reflect Debian-style defaults, reinforcing distro-shaped fixture design.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/01_chpasswd--root_nopam/config/etc/shadow`

- **Purpose**: Password/aging database fixture used by `chpasswd` tests.
- **Important symbols/config**: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most others are locked with `*`, `Debian-exim` locked with `!`; aging fields are populated (`0:99999:7` pattern).
- **Dependencies**: Must match `/etc/passwd` usernames exactly; semantics depend on shadow-utils parsing and hash support.
- **Integration role**: Central input state for verifying how `chpasswd` updates credentials in the root/no-PAM test path (path-name inference).
- **Risks**: Legacy MD5 hash format may be intentionally historical but can be fragile if defaults shift to stronger algorithms only; mismatched lock markers (`*` vs `!`) can affect behavior assertions.
- **Study notes**: This fixture likely captures an old-but-realistic baseline to test compatibility paths, especially around root password handling and account lock states.

