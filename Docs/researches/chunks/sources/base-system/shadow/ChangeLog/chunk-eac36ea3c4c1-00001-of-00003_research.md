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
