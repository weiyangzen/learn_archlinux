# Research: sources/base-system/linux-pam/ChangeLog.old/ChangeLog-CVS

Source group: `group-003687-c0cc7ca7625e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/ChangeLog.old/ChangeLog-CVS`

### Purpose
Historical CVS-era change log for Linux-PAM, covering roughly **2005-09 to 2011-10**. It records release bumps, module behavior changes, security fixes, build-system evolution, documentation migration, and translation updates.  
It is explicitly marked obsolete on **2011-10-26**: manual maintenance stopped, with future process moved to `README-hacking`.

### Important Symbols / Configuration / Interfaces
- Repeatedly touched build/config files:
  - `configure.in`, `Makefile.am`, `m4/*.m4`
  - frequent feature checks: `libaudit`, `libtirpc`, `crypt_r`, `xauth`, cross-compiling support, static modules.
- Major PAM module areas repeatedly modified:
  - `pam_unix`, `pam_env`, `pam_namespace`, `pam_access`, `pam_selinux`, `pam_limits`, `pam_xauth`, `pam_tally2`, `pam_pwhistory`, `pam_exec`.
- Notable interface/config additions documented in log:
  - new PAM items/APIs like `PAM_AUTHTOK_TYPE`, `pam_get_authtok*`.
  - extended control syntax updates in `pam.conf-syntax.xml` (including substacks, action semantics).
  - many new module options (`quiet`, `noaudit`, `serialize`, `mount_private`, `set_all`, etc.).
- Security-relevant CVE mentions:
  - `CVE-2011-3149`, `CVE-2011-3148` (`pam_env`)
  - `CVE-2010-3853` (`pam_namespace`)
  - `CVE-2010-3430`, `CVE-2010-3431` (privilege handling in modules like `pam_env`, `pam_mail`, `pam_xauth`)
  - `CVE-2007-0003` (`pam_unix` password comparison)

### Dependencies
From entries, key external/runtime dependencies include:
- `libaudit`, `libselinux`, `libtirpc`, `libdb`, `xcrypt`/`crypt_r`, RPC/NIS headers/functions (`innetgr`, `yp_*`), `xauth`.
- OS/kernel interfaces: `/proc/self/loginuid`, `/sys/class/tty/console/active`, mount flags (`MS_PRIVATE`, `MS_REC`), keyring syscalls.
- Build/documentation toolchain: autoconf/automake, DocBook/XML/XSL tooling, gettext.

### Integration Role
This file is a **research index** for:
- locating when/why behavior changed in specific modules,
- tracing introduction/deprecation of options/features,
- identifying security hardening points and regression windows,
- mapping docs/tests added alongside code changes (especially `xtests` growth and manpage/XML migration).

### Risks / Caveats
- Not source of current behavior after CVS/manual log retirement; later truth must come from git history and current docs.
- High noise from translation and doc regeneration entries can obscure functional/security deltas.
- Dense references to renamed/removed files and old paths (e.g., SGML-era docs, removed modules) can mislead if read as current structure.

### Study Notes
- Prioritize entries for `pam_unix`, `pam_env`, `pam_namespace`, `pam_access`, `pam_selinux` for behavior/security lineage.
- Use CVE-tagged commits as anchors, then inspect surrounding entries for prerequisite refactors.
- Separate “mechanical” churn (po/doc/build) from semantic changes before drawing conclusions.
- Treat this log as chronology metadata; validate all conclusions against actual source snapshots/tests.

