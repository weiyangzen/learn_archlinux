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
