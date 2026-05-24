## `sources/base-system/shadow/man/po/pt.po` (chunk `39bcbeef8067-00002-of-00002`)

- **Purpose**
  - Portuguese (`pt`) gettext catalog for Shadow suite manpages.
  - This chunk covers translations for account/group/session tooling docs: `newusers`, `newgrp`, `logoutd`, `login.defs`, `login.access`, `login`, `limits`, `lastlog`, `gshadow`, `grpck`, `groups`, `groupmod/groupadd/groupdel/groupmems/gpasswd`, `faillog`, `chpasswd/chgpasswd`, `chfn/chsh/chage/expiry`.

- **Important symbols/configuration**
  - PO structure: `#: source.xml:line`, `msgid`, `msgstr`.
  - Markup placeholders that must remain structurally intact: `<command>`, `<option>`, `<filename>`, `<replaceable>`, `<phrase condition="...">`, `<citerefentry>`.
  - Security/config keys repeatedly referenced: `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `SHA_CRYPT_MIN_ROUNDS`, `SHA_CRYPT_MAX_ROUNDS`, `UID_MIN/MAX`, `SYS_UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_GID_MIN/MAX`, `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`, `TTYGROUP`, `TTYPERM`, `LOGIN_RETRIES`, `LOGIN_TIMEOUT`.

- **Dependencies**
  - Depends on upstream Shadow XML manpage sources (`*.xml`) and gettext toolchain.
  - Semantically tied to PAM behavior and system files documented here (`/etc/login.defs`, `/etc/{passwd,shadow,group,gshadow}`, `/var/log/{lastlog,faillog}`, `/var/run/utmp`).

- **Integration role**
  - Provides localized operational/security documentation for system admins and users in Portuguese.
  - Acts as a translation layer only; does not change runtime behavior, but strongly affects operator understanding of account policy and auth flows.

- **Risks**
  - **Placeholder/markup breakage risk:** malformed tags or altered placeholders can break manpage rendering or drop conditional text.
  - **Semantic drift risk:** mistranslations in security-sensitive guidance (password policy, lockout, UID/GID handling) can lead to misconfiguration.
  - **Quality inconsistencies observed:** occasional typos/awkward fragments (e.g., mixed-language artifacts, punctuation/spacing issues) suggest possible translator or merge noise.
  - **Upstream policy staleness exposure:** docs mention legacy crypto methods (DES/MD5/NONE); translation may faithfully carry outdated guidance if upstream text is old.

- **Study notes**
  - Treat this file as a high-impact docs artifact for auth/account lifecycle.
  - For auditing, prioritize:
    1. placeholder/tag parity vs `msgid`,
    2. correctness of numeric/policy terms,
    3. consistency of terminology for login/account/group concepts,
    4. sections tied to PAM and lockout behavior (`login.defs`, `faillog`, `chpasswd/newusers`).
