# Research: sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/login.defs

Source group: `group-004717-8325bc24732f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `grpunconv` chroot test run as root.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with fixed low GIDs.
  - `nogroup` at GID `65534`.
  - Test account group `myuser:x:424242:`.
  - Password field is `x` for all groups, indicating shadow-group usage.
- **Dependencies**: Must stay consistent with `/etc/gshadow` group names and with primary GIDs referenced by `/etc/passwd`.
- **Integration role**: Input file that `grpunconv` will read/update during conversion from shadowed group data.
- **Risks**:
  - Any name/GID drift vs `passwd`/`gshadow` can cause conversion warnings or partial updates.
  - World-readable group file may expose sensitive values if conversion writes real group passwords here.
- **Study notes**: Validate whether post-test expectations require `x` placeholders to remain or be replaced for specific groups.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/gshadow`
- **Purpose**: Shadow-group companion file containing restricted group auth/admin/member metadata.
- **Important symbols/config**:
  - Most groups use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`.
  - `myuser` has an MD5-style hash (`$1$...`) in the group-password field.
  - Admin/member fields are empty across entries.
- **Dependencies**: Must align one-to-one with `/etc/group` entries for deterministic conversion behavior.
- **Integration role**: Primary source of group password data for `grpunconv` merge/unshadow behavior.
- **Risks**:
  - Mixed markers (`*`, `x`, hash) exercise edge paths; parser differences may produce distro/version-specific results.
  - MD5 hash indicates intentionally weak/legacy fixture data.
- **Study notes**: Track exactly how `myuser`/`crontab`/`Debian-exim` are transformed after `grpunconv`, since they are the nontrivial cases.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/login.defs`
- **Purpose**: Shadow/login policy configuration fixture in chroot, giving predictable defaults for account tools.
- **Important symbols/config**:
  - `MAIL_DIR /var/mail`, `ENV_SUPATH`, `ENV_PATH`.
  - Logging toggles: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`.
  - UID/GID allocation ranges: `UID_MIN/GID_MIN 1000`, max `60000`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - `USERGROUPS_ENAB yes`, `UMASK 022`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
- **Dependencies**: Consumed by shadow utilities; some knobs are overridden/obsoleted by PAM (as comments indicate).
- **Integration role**: Provides deterministic policy context during user/group tool execution inside the test chroot.
- **Risks**:
  - Many settings are documented as PAM-obsoleted, so effective behavior can differ if PAM stack is present.
  - No explicit `ENCRYPT_METHOD`; hash algorithm behavior may come from PAM/libc defaults.
- **Study notes**: For failures, distinguish tool-level behavior from PAM-level behavior before attributing root cause to `login.defs`.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/passwd`
- **Purpose**: Plain account database fixture paired with `/etc/shadow`.
- **Important symbols/config**:
  - Regular system/service users plus `myuser` (`UID/GID 424242`) and `testsuite` (`UID/GID 424243`).
  - `myuser` home is `/home/` (non-user-specific path), shell `/bin/sh`.
  - `testsuite` has empty password field directly in passwd (`testsuite::...`) and no corresponding shadow entry.
- **Dependencies**: Should map to `/etc/shadow` for shadowed accounts and to `/etc/group` for primary GIDs.
- **Integration role**: Completeness/consistency fixture that may intentionally include anomalous records to test robustness.
- **Risks**:
  - `testsuite` missing from `/etc/shadow` is a deliberate inconsistency that can trigger conversion or validation edge cases.
  - Nonstandard home path for `myuser` may affect unrelated login/path checks in broader tests.
- **Study notes**: Check whether test assertions expect shadow-repair behavior or tolerance of incomplete passwd/shadow pairing.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config_chroot/etc/shadow`
- **Purpose**: Shadow password fixture with password hashes and aging metadata.
- **Important symbols/config**:
  - `root` and `myuser` use MD5-style hashes (`$1$...`).
  - Most system users have `*` (disabled password), `Debian-exim` uses `!` (locked).
  - Aging fields mostly `12977/12991:0:99999:7`.
  - No entry for `testsuite`.
- **Dependencies**: Must correspond to `/etc/passwd` shadowed users; interacts with `login.defs` aging defaults and PAM stack.
- **Integration role**: Provides account auth state for chrooted shadow-tool execution; also a consistency baseline.
- **Risks**:
  - Legacy MD5 hashes are weak by modern standards (acceptable for fixture use, risky in real systems).
  - Missing `testsuite` shadow record can surface parser/conversion corner cases.
- **Study notes**: Treat this file as intentional mixed-state data (locked, disabled, hashed, missing) to validate tool behavior under imperfect inputs.

