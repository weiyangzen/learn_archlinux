# Research: sources/base-system/shadow/ChangeLog

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/ChangeLog`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/ChangeLog/chunk-eac36ea3c4c1-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/shadow/ChangeLog/chunk-eac36ea3c4c1-00002-of-00003_research.md` |
| 3 | 524288-679886 | `Docs/researches/chunks/sources/base-system/shadow/ChangeLog/chunk-eac36ea3c4c1-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eac36ea3c4c1-00001-of-00003`

## `sources/base-system/shadow/ChangeLog` (chunk `00001/00003`)

### Purpose
This chunk is a historical maintenance log for `shadow` (mostly 2008–2022 in reverse chronological order). It documents behavior changes, security fixes, build/config toggles, and manpage/translation updates across many tools (`useradd`, `usermod`, `userdel`, `passwd`, `su`, `login`, etc.).

### Important symbols / configuration surfaced in this chunk
- Security/CVE references:
  - `CVE-2013-4235` (TOCTTOU around directory/file copy logic, later regressions/fixes).
  - `CVE-2017-2616` equivalent fix in `su`.
  - `CVE-2011-0721` (newline injection in `chfn/chsh` fields).
- Major feature/config flags:
  - `USE_PAM`, `--enable-account-tools-setuid`
  - `ENABLE_SUBIDS`, subordinate ID files `/etc/subuid`, `/etc/subgid`
  - TCB-related: `USE_TCB`, `TCB_AUTH_GROUP`, `TCB_SYMLINKS`
  - `--root` support rollout across many binaries
  - `--prefix` and path-prefix handling
- Policy/default knobs mentioned repeatedly:
  - `UID_MIN/MAX`, `SYS_UID_MIN/MAX`, `GID_MIN/MAX`, `LASTLOG_UID_MAX`
  - `CREATE_HOME`, `CREATE_MAIL_SPOOL`, `HOME_MODE`
  - password hashing/salt controls (`SHA_*`, `ENCRYPT_METHOD`, bcrypt introduction)

### Dependencies and external integration signals
- PAM/libpam and PAM service files
- SELinux/libsemanage integration and labeling behavior
- NSS/SSSD/winbind/LDAP interaction and performance
- `nscd` cache flushing support
- Build toolchain/autoconf/automake conditionals; CI workflows; translation tooling (`xml2po` → `itstool`)

### Integration role in the repository
- Acts as a cross-cutting change index linking subsystem evolution:
  - account DB I/O (`commonio`, `pwio`, `groupio`, `shadowio`, `sgroupio`)
  - account-management CLI behavior and option semantics
  - security hardening and lock/error-handling conventions
  - documentation/manpage truth updates
- Useful for tracing when behavior or defaults changed before examining current source/manpages.

### Risks / caveats
- It is not executable spec: entries can be incomplete, typo-prone, or later reverted.
- High churn areas (`su`, `user*`, `copydir`, `commonio`) indicate regression-prone surfaces.
- Security-sensitive logic (locking, TOCTTOU, privilege/PAM/SELinux interactions) changed repeatedly; current code must be verified directly.
- Chunk is partial (`00001/00003`), so conclusions are incomplete without remaining chunks.

### Study notes
- Prioritize deep reads in code/manpages for:
  - `copy_tree`/`copydir` + lock/update paths in `commonio`
  - `useradd/usermod/userdel` around subids, home moves, and `--root`
  - `su/login` signal/session/PAM flow
- Build a timeline checklist from this log for security-relevant commits, then map each to current implementation/tests.

### Chunk 2: `chunk-eac36ea3c4c1-00002-of-00003`

## `sources/base-system/shadow/ChangeLog` (chunk `00002/00003`)

### Purpose
This chunk is a historical maintenance ledger for `shadow` (roughly 2008→2005 in this slice). It documents why behavior changed across account-management tools (`useradd/usermod/userdel`, `passwd`, `login`, `su`, `newusers`, `group*`, `chage`, etc.), with heavy emphasis on hardening, portability, and packaging/docs workflows.

### Important symbols / configuration surfaced
- Build/feature toggles: `USE_PAM`, `SHADOWGRP`, `WITH_AUDIT`, `USE_SHA_CRYPT`, `--with-selinux`, `--with-sha-crypt`, `--enable/disable-man`.
- Login.defs knobs repeatedly touched:
  `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `SHA_CRYPT_MIN_ROUNDS`, `SHA_CRYPT_MAX_ROUNDS`,
  `UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_UID_MIN/MAX`, `SYS_GID_MIN/MAX`,
  `USERGROUPS_ENAB`, `MAX_MEMBERS_PER_GROUP`, `MAIL_DIR`, `UMASK`, `ENV_PATH`, `ENV_SUPATH`, `LOG_UNKFAIL_ENAB`, `SULOG_FILE`.
- Key internal APIs introduced/refined:
  `find_new_uid()`, `find_new_gid()`, `fail_exit()`, `crypt_make_salt()`,
  `xgetpwnam/xgetpwuid/xgetgrnam/xgetgrgid/xgetspnam`,
  `nscd_flush_cache()`, lock/unlock flows in `commonio`/`pwio`/`groupio`.

### Dependencies and external integration
- Auth/security stacks: PAM, SELinux, Linux audit (`libaudit`).
- C library/NSS behavior: `getpwnam*` reentrant handling, `nscd` cache invalidation.
- Crypto/runtime behavior: `crypt()`, SHA256/SHA512 salt/round handling.
- Tooling/docs/i18n pipeline: gettext, xml2po, DocBook XML/XSL, generated/manpage translation infra.

### Integration role in the codebase
This changelog chunk is high-value design history for:
- why many tools moved to `getopt_long`,
- why lock/unlock + `fail_exit` patterns exist,
- why account/group updates are ordered carefully,
- why NSS/PAM/SELinux/audit conditionals are spread through sources,
- why manpage and translation build logic is complex.

It is effectively the rationale map for today’s defensive patterns in account DB mutation code.

### Risks / caveats for researchers
- Very noisy with translation/manpage churn; easy to miss security-relevant entries.
- Some entries are typo-fixes/formatting only; signal-to-noise is uneven.
- It is historical intent, not proof of current behavior; always verify against current source.
- Conditional behavior (`PAM`, `SHADOWGRP`, `SELinux`, `audit`) means one fix may apply only to some builds.

### Study notes
- Prioritize entries mentioning: overflows, locking/unlocking, audit/syslog, option parsing, and DB consistency.
- Cross-check these hotspots in current tree: `src/useradd.c`, `src/usermod.c`, `src/userdel.c`, `src/login.c`, `src/passwd.c`, `src/newusers.c`, `lib/commonio.c`, `libmisc/salt.c`.
- Treat repeated “unlock on exit / fail_exit” and “xget* adoption” as core architectural pivots in this period.

### Chunk 3: `chunk-eac36ea3c4c1-00003-of-00003`

## CHUNK Notes — `sources/base-system/shadow/ChangeLog` (part 3 of 3)

**Purpose**
- This chunk is a long historical maintenance log (roughly 1996–2005 tail section) for shadow-utils.
- It records feature additions, security fixes, portability work, man-page updates, build-system changes, and i18n churn.

**Important Symbols / Configuration Seen**
- Build/config macros and switches: `USE_PAM`, `SHADOWPWD`, `LOGIN_ACCESS`, `AC_SYS_LARGEFILE`, `AC_GNU_SOURCE`, `AC_CHECK_FUNCS(fseeko)`.
- Security/auth toggles and defaults in `login.defs`: `SU_WHEEL_ONLY`, `CHFN_AUTH`, `CHSH_AUTH`, `PASS_*`, `UMASK`, `NOLOGIN_STR` (removed), `CREATE_MAIL_SPOOL`.
- PAM/SELinux integration points repeatedly mentioned (`pam_open_session`, `matchpathcon`, PAM service files under `etc/pam.d`).

**Dependencies and External Interfaces**
- PAM (`libpam`, `libpam_misc`) became central; many code paths split by PAM/non-PAM.
- SELinux support introduced and expanded (policy-aware file creation/labeling and auth behavior changes).
- gettext/po tooling heavily used (`make update-po`, plural-form fixes, UTF-8 conversions).
- Autotools and packaging plumbing (`configure.in`, `Makefile.am`, dist fixes, libtool/static/shared adjustments).

**Integration Role in Repo Understanding**
- Explains why many modules look conditionalized and duplicated (`login.c` vs `login_nopam.c`, PAM/non-PAM branches).
- Maps doc migration from roff/Attic content toward DocBook XML manpages and large translation imports.
- Captures removal of legacy subsystems (Kerberos/desrpc fragments, TCFS, RADIUS, old dbm/Attic code), which is key for reading current code boundaries.

**Risks / Caveats**
- ChangeLog quality is uneven: many typo-heavy entries and many early `*** empty log message ***` commits.
- Large “reindent all source” commits and mass translation/doc updates can hide semantic changes.
- Mentions of security bugs are valuable but not self-contained; exact fix logic must be confirmed in source commits/files.

**Study Notes**
- Use this chunk as a chronology index, not as authoritative behavior spec.
- For security-relevant items (e.g., useradd mailbox creation, `pwdcheck` auth issues, `vipw` race fix), cross-read affected source files and release notes.
- Track high-signal periods: 2003–2005 shows major cleanup/refactor waves (PAM split, SELinux, large-file, docs/i18n standardization).
