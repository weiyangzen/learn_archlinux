# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/gshadow

Source group: `group-004755-c49bb36e8d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/group)

- **Purpose:** Baseline group database fixture for a chrooted `useradd --root` test case.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:members`. Contains canonical low GIDs (`root`=0, daemon/service groups), `users`=100, `nogroup`=65534, plus distro-specific service groups (`crontab`=101, `Debian-exim`=102).
- **Dependencies:** Must stay name/GID-aligned with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role:** `useradd` consults this file for GID existence, default group assignment behavior, and next available IDs/group conflict checks.
- **Risks:** Any drift in GID mapping versus `passwd`/`gshadow` can create false negatives/positives in test outcomes.
- **Study notes:** Good fixture for validating deterministic behavior in a Debian-like legacy baseline, especially around reserved/system groups.

## [sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/gshadow)

- **Purpose:** Shadowed group metadata fixture paired with `group`.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`. Most groups use `*` (non-usable/locked group password), while `crontab` and `Debian-exim` use `x` placeholders.
- **Dependencies:** Requires 1:1 group-name parity with `/etc/group`; tooling expects synchronized entries when groups are created/modified.
- **Integration role:** `useradd`/shadow utilities may update membership or create corresponding secure group entries when adding users/groups.
- **Risks:** Inconsistent marker usage (`*` vs `x`) can expose parser/compat edge cases if code assumes one convention.
- **Study notes:** Useful for testing that `--root` writes both public and shadow group DBs consistently, not just `/etc/group`.

## [sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/passwd)

- **Purpose:** Baseline account database fixture for chrooted user creation tests.
- **Important symbols/configuration:** `/etc/passwd` format `name:pw:UID:GID:gecos:home:shell`. Includes root/system/service users, `nobody` (65534), and `Debian-exim` with `/bin/false`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; account names must map to `/etc/shadow` rows.
- **Integration role:** `useradd --root` reads UID/GID occupancy and default account namespace from this file before appending new entries.
- **Risks:** If fixture UID space is not what test expects, “next UID” assertions can fail nondeterministically across policy settings.
- **Study notes:** Presence of only low/system UIDs makes this a strong baseline for asserting default regular-user allocation behavior.

## [sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config/etc/shadow)

- **Purpose:** Secure password/aging fixture aligned with `passwd`.
- **Important symbols/configuration:** `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Root has an MD5-style `$1$...` hash; many service accounts are `*`-locked; `Debian-exim` uses `!` (explicit lock). Aging defaults mostly `0:99999:7`.
- **Dependencies:** Requires account-name parity with `/etc/passwd`; file semantics are consumed by shadow library utilities.
- **Integration role:** `useradd` should create new shadow entries correctly under chroot with expected lock/aging defaults.
- **Risks:** Legacy MD5 root hash is intentionally insecure by modern standards; acceptable for fixture realism but not production.
- **Study notes:** Mixed lock markers (`*` vs `!`) are valuable for compatibility-path testing in authentication/account-management code.

