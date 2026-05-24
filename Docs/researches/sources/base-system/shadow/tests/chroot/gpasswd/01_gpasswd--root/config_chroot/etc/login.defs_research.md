# Research: sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/login.defs

Source group: `group-004687-f42e1f81ff89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/group`
- **Purpose**: Defines group database for the chroot test fixture used by `gpasswd` root-path tests.
- **Important symbols/config**: Standard system groups (`root`, `tty`, `sudo`, etc.), high-ID test group/user mapping (`myuser:x:424242:`), and `disk:x:6:` present for realistic baseline.
- **Dependencies**: Must stay consistent with `/etc/gshadow` for group names and with `/etc/passwd` for primary/supplementary GIDs.
- **Integration role**: Provides target groups that `gpasswd` manipulates (membership/admin/password metadata paired in `gshadow`).
- **Risks**: Drift from `gshadow` or passwd GIDs can produce false failures unrelated to `gpasswd` logic.
- **Study notes**: `myuser` has a dedicated high numeric GID to avoid collisions with system ranges.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/gshadow`
- **Purpose**: Secure group-shadow metadata backing `/etc/group` in the fixture.
- **Important symbols/config**: Most entries use `*` (locked/no usable group password); a few use `x` (`crontab`, `Debian-exim`, `myuser`) to indicate password state placeholder.
- **Dependencies**: One-to-one name alignment expected with `/etc/group`; `gpasswd` updates this file directly for group password/admin/member fields.
- **Integration role**: Primary state file for `gpasswd` behavior verification under chroot.
- **Risks**: Missing/extra group names versus `/etc/group` can break parser/update behavior and mask test intent.
- **Study notes**: Admin/member fields are empty across entries, so tests likely focus on root privilege handling rather than pre-seeded memberships.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/login.defs`
- **Purpose**: Global shadow/login policy config included to make chroot environment behave like a real distro baseline.
- **Important symbols/config**: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, `UMASK 022`, password aging (`PASS_MAX_DAYS`, etc.), UID/GID ranges (`1000-60000`), and logging toggles (`SYSLOG_SU_ENAB`, `SYSLOG_SG_ENAB`).
- **Dependencies**: Consumed by shadow utilities and partially by PAM-backed flows; comments explicitly note many options are PAM-obsoleted.
- **Integration role**: Stabilizes defaults for account/group tooling invoked during tests; reduces host-environment dependence.
- **Risks**: Some settings may be ignored in PAM contexts, so assuming direct effect in tests can be misleading.
- **Study notes**: This is mostly stock Debian-style content; key value is reproducibility, not custom policy behavior.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/passwd`
- **Purpose**: User account table for the chroot fixture.
- **Important symbols/config**: `root` with `/bin/bash`; service users; `myuser` (`uid/gid 424242`); `testsuite` user with **empty password field** (`::`) and `/bin/bash`.
- **Dependencies**: UID/GID links to `/etc/group`; password/auth state expected in `/etc/shadow`.
- **Integration role**: Supplies principals that `gpasswd` may validate/resolve when editing group membership.
- **Risks**: `testsuite` exists here but has no corresponding shadow entry in provided data, which can trigger account-lookup edge behavior if referenced.
- **Study notes**: High-numbered test IDs (`424242+`) isolate fixture users from system-account ranges.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config_chroot/etc/shadow`
- **Purpose**: Secure password-aging/auth database for passwd accounts in fixture.
- **Important symbols/config**: `root` and `myuser` have MD5-hash style entries (`$1$...`), many system users locked with `*`, `Debian-exim` locked with `!`; aging fields set (`0:99999:7` pattern).
- **Dependencies**: Should align with `/etc/passwd` usernames for shadow-aware tools.
- **Integration role**: Enables realistic auth/account-state parsing when shadow suite binaries run in chroot.
- **Risks**: `testsuite` appears in passwd but not here; if test paths touch auth/shadow consistency checks, this mismatch may be intentional but fragile.
- **Study notes**: Password hashes are test data and weak by modern standards (MD5), acceptable for isolated fixture use only.

