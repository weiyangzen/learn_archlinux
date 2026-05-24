# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/login.defs

Source group: `group-004675-bbd22e37dbad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/group`
- **Purpose:** Baseline group database inside the chroot fixture used by the `chpasswd` root+PAM test scenario.
- **Important symbols/config:**
  - Standard system groups (`root:0`, `daemon:1`, `tty:5`, etc.).
  - Test-specific high GID group: `myuser:x:424242:`.
  - `nogroup:x:65534:` present for unprivileged mapping.
- **Dependencies:** Must align with [`etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/passwd) primary GIDs and [`etc/gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/gshadow) group names.
- **Integration role:** Provides NSS/group resolution context while password updates run in isolated chroot.
- **Risks:** `testsuite` user in passwd has GID `424243` with no matching group entry; this inconsistency is likely intentional but can affect tools that validate account/group coherence.
- **Study notes:** Confirm whether the test expects strict group integrity or only password-change behavior.

## `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/gshadow`
- **Purpose:** Secure group metadata companion for `/etc/group` (group password/admin/member fields).
- **Important symbols/config:**
  - Mostly locked/no-login group passwords via `*`.
  - A few entries use `x` (`crontab`, `Debian-exim`, `myuser`), showing mixed placeholder conventions.
  - Empty admin/member lists across entries.
- **Dependencies:** Name-level coupling with [`etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/group); parsers expect matching group set.
- **Integration role:** Not central to `chpasswd`, but part of full shadow-utils account DB realism in the chroot.
- **Risks:** Mixed `*`/`x` semantics may trigger different behavior in strict group-management tooling; no `testsuite` group entry here either.
- **Study notes:** Check whether any test helper runs `grpck`/consistency checks as part of setup or teardown.

## `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/login.defs`
- **Purpose:** Shadow-utils defaults file to keep behavior deterministic inside test chroot.
- **Important symbols/config:**
  - Password-aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - Identity ranges: `UID_MIN/GID_MIN 1000`, max `60000`.
  - Session/env defaults: `ENV_SUPATH`, `ENV_PATH`, `UMASK 022`, `TTYGROUP tty`, `TTYPERM 0600`.
  - `ENCRYPT_METHOD` is commented out; file notes many options are PAM-obsoleted.
- **Dependencies:** Interacts with shadow tools and PAM stack behavior in this `root_pam` scenario.
- **Integration role:** Acts as local policy baseline so tests don’t inherit host `/etc/login.defs`.
- **Risks:** PAM may override many knobs, so apparent settings can be non-effective; easy source of false assumptions in test interpretation.
- **Study notes:** When reviewing failures, separate values consumed by shadow binaries from values ignored due to PAM handling.

## `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/passwd`
- **Purpose:** Account identity map fixture (UID/GID/home/shell) for chrooted password-change tests.
- **Important symbols/config:**
  - `root` uses `x` placeholder (expects shadow entry).
  - `myuser:x:424242:424242::/home/:/bin/sh` is the high-ID test user.
  - `testsuite::424243:424243::/home:/bin/bash` has **empty passwd field** and a unique UID/GID pair.
- **Dependencies:** Links to [`etc/shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/shadow) for password hashes and [`etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/group) for primary groups.
- **Integration role:** Defines pre-test user state that `chpasswd` will mutate or validate.
- **Risks:** `testsuite` lacks matching shadow/group entries; this is a strong edge-case signal and may intentionally exercise fallback/error paths.
- **Study notes:** Track which user(s) test vectors actually target; `testsuite` likely exists to probe non-shadow or inconsistent-account handling.

## `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/shadow`
- **Purpose:** Secure password/aging store used by `chpasswd` operations.
- **Important symbols/config:**
  - `root` and `myuser` have MD5-crypt hashes (`$1$...`).
  - Most system accounts are disabled with `*`; `Debian-exim` locked with `!`.
  - Common aging tuple shape: `lastchg:min:max:warn` as `12977/12991:0:99999:7`.
- **Dependencies:** Must correspond to passwd entries using `x` in [`etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/passwd).
- **Integration role:** Primary mutation target for non-PAM direct updates, or reference state when PAM-mediated updates are tested.
- **Risks:** No `testsuite` shadow entry; legacy MD5 hashes are weak by modern policy (fine for deterministic fixtures but relevant if reused elsewhere).
- **Study notes:** Verify whether expected outcomes include hash algorithm changes, lock-state changes, or only password replacement with aging-field preservation.

