# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/gshadow

Source group: `group-004679-dfd413b365bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a chrooted `chsh` test case (`01_chsh--root`), providing deterministic group database contents.
- **Important symbols/config**: Standard system groups with fixed GIDs (`root:0`, `shadow:42`, `users:100`, `nogroup:65534`), plus distro-flavored entries like `crontab:101` and `Debian-exim:102`.
- **Dependencies**: Consumed by libc/NSS lookups inside the test chroot and by shadow-utils binaries under test.
- **Integration role**: Establishes expected group identity mapping so account/shell-change behavior is tested against known IDs and names.
- **Risks**: Test portability can be sensitive to hard-coded distro-era group sets/GIDs; adding/removing groups in fixture may alter expected behavior in subtle ways.
- **Study notes**: No member lists are populated (empty 4th field), so this fixture targets baseline group resolution rather than supplementary-group membership logic.

### `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) matching the `group` entries.
- **Important symbols/config**: Most entries use `*` (locked/no usable group password). `crontab` and `Debian-exim` use `x`, indicating password data delegated elsewhere/placeholder semantics in this fixture context.
- **Dependencies**: Used by shadow-aware group management paths and consistency checks between `group` and `gshadow`.
- **Integration role**: Ensures the chroot environment has a complete pair of group files so tools expecting both files do not fail.
- **Risks**: Inconsistency with `group` (missing or reordered entries) can cause tool warnings/errors; semantics of `*` vs `x` can matter if tests expand into group-password logic.
- **Study notes**: Member/admin fields are empty throughout, reinforcing that this fixture is for account baseline, not delegated group administration scenarios.

### `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining users available in the chroot test.
- **Important symbols/config**: `root` is `uid/gid 0` with shell `/bin/bash`; most service accounts use `/bin/sh`; `sync` uses `/bin/sync`; `Debian-exim` uses `/bin/false`; includes `nobody:65534`.
- **Dependencies**: Primary identity source for `chsh` target-user resolution, UID/GID mapping, home/shell validation.
- **Integration role**: Provides the account set against which root-initiated shell changes are exercised.
- **Risks**: Shell path assumptions (`/bin/bash`, `/bin/sh`) may break if test rootfs layout differs; hard-coded account list reflects Debian-like defaults and may diverge from other environments.
- **Study notes**: Presence/absence of normal non-system interactive users is notable; this case appears focused on root/system-account behavior rather than regular-user workflows.

### `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/shadow`
- **Purpose**: Secure password-aging fixture (`/etc/shadow`) aligned with `passwd`.
- **Important symbols/config**: `root` has an MD5-crypt hash (`$1$...`) and aging fields (`min 0`, `max 99999`, `warn 7`); most service accounts are locked with `*`; `Debian-exim` uses `!` (explicitly disabled login).
- **Dependencies**: Read by PAM/shadow routines during authentication/authorization checks in `chsh` execution paths.
- **Integration role**: Enables realistic privileged account state for root-focused `chsh` tests while keeping service accounts non-login.
- **Risks**: Legacy MD5 hash format may trigger policy/tooling differences on modern systems; mismatches with `passwd` usernames can cause lookup failures.
- **Study notes**: Date fields are fixed numeric day counts, indicating deterministic fixture behavior rather than dynamic “current date” password aging scenarios.

