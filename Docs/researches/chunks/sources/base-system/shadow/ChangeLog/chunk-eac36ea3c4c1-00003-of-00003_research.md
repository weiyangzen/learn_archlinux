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
