# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/login.defs

Source group: `group-004681-c49fc33c2013`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/group`

- **Purpose:** Static group database for a chrooted `chsh` root-focused test fixture.
- **Important symbols/config:** Standard system groups (`root`, `tty`, `sudo`, etc.) plus test-specific `myuser:x:424242:`.
- **Dependencies:** Parsed with NSS/libc group lookups; must stay consistent with GIDs referenced in [`passwd`](sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/passwd).
- **Integration role:** Provides primary/supplementary group resolution when test users are evaluated inside chroot.
- **Risks:** `testsuite` user in `passwd` has GID `424243`, but no corresponding group entry here; can trigger fallback/edge-path behavior.
- **Study notes:** Useful for validating how `chsh` behaves when group metadata is partially incomplete but root context is used.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/gshadow`

- **Purpose:** Shadowed group-password/admin/member database paired with `group`.
- **Important symbols/config:** Mostly locked entries (`*`), with `x` for a few groups (`crontab`, `Debian-exim`, `myuser`) indicating password in `/etc/gshadow` fielding conventions.
- **Dependencies:** Consumed by shadow tools (`gpasswd`, `newgrp`) and consistency checks against `group`.
- **Integration role:** Completes realistic account DB set for chroot tests, even if `chsh` does not directly manipulate group secrets.
- **Risks:** Divergence from `group` membership/admin fields can create nondeterministic behavior in broader suite interactions.
- **Study notes:** Here it is intentionally minimal (no members/admin lists), suggesting the test scope is shell/account mutation, not group admin flows.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/login.defs`

- **Purpose:** Global shadow/login policy defaults inside test chroot.
- **Important symbols/config:**  
  - `ENV_SUPATH`, `ENV_PATH` set explicit execution paths.  
  - `UMASK 022`, password aging (`PASS_MAX_DAYS 99999`, `PASS_WARN_AGE 7`).  
  - UID/GID allocation ranges (`1000-60000`).  
  - `CHFN_RESTRICT rwh`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.  
- **Dependencies:** Read by shadow utilities (`useradd/usermod/userdel/chfn/chsh` family depending on build/runtime behavior) and PAM-adjacent flows.
- **Integration role:** Stabilizes defaults so test outcomes do not depend on host login policy.
- **Risks:** Many options are PAM-obsoleted; behavior can differ by distro/build flags, so tests relying on these fields may be fragile across environments.
- **Study notes:** Key to isolate what `chsh` actually honors vs ignores in modern PAM-based stacks.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/passwd`

- **Purpose:** Core account records used by `chsh` target selection and shell field updates.
- **Important symbols/config:**  
  - `root` uses `/bin/bash`.  
  - `myuser` UID/GID `424242`, shell `/bin/sh`.  
  - `testsuite` UID/GID `424243`, shell `/bin/bash`, **empty password marker** (`::`) in passwd entry style.
- **Dependencies:** Must align with `shadow` for password-aging/auth metadata and with `group` for valid primary GIDs.
- **Integration role:** Supplies identities and current shells for mutation/assertion in the test case.
- **Risks:** `testsuite` exists here but has no corresponding `shadow` entry; can intentionally exercise error/compatibility paths, but may also cause auth/account-tool variance.
- **Study notes:** Presence of both privileged (`root`) and synthetic high-UID users suggests coverage of root-invoked shell-change semantics across user types.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/shadow`

- **Purpose:** Secure password/aging backend for accounts in passwd.
- **Important symbols/config:**  
  - Hashes use MD5 format prefix (`$1$...`) for `root` and `myuser`.  
  - Most system accounts locked with `*`; `Debian-exim` locked with `!`.  
  - Aging fields mostly `:12977/12991:0:99999:7`.
- **Dependencies:** Consumed by shadow authentication/account tooling; logically paired to `passwd`.
- **Integration role:** Enables realistic auth/account state while running `chsh` in chroot.
- **Risks:** Missing `testsuite` entry (present in passwd) is a deliberate inconsistency or potential fixture defect; can change code path under strict shadow checks.
- **Study notes:** Mixed lock markers (`*` vs `!`) can help detect whether code differentiates “no login” semantics.

## FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/shells`

- **Purpose:** Whitelist of valid login shells for shell-change validation.
- **Important symbols/config:** Only `/bin/bash` and `/bin/dash` are allowed.
- **Dependencies:** `chsh` shell validation commonly references this file.
- **Integration role:** Constrains acceptable shell targets inside test environment.
- **Risks:** Many accounts currently use `/bin/sh` in passwd, which is not listed; behavior depends on whether code validates current shell, requested shell, root exemptions, and `/bin/sh` symlink handling.
- **Study notes:** This file is likely central to the `01_chsh--root` scenario, especially for root-only bypass/permission checks around shell policy.

