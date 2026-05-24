## CHUNK Notes — `sources/base-system/shadow/man/po/da.po` (bytes 262144–355888)

### Purpose
Danish gettext catalog (`.po`) for Shadow suite manpages. This chunk localizes documentation text for `su`, `suauth`, `useradd`, `userdel`, `usermod`, and `vipw/vigr`, including options, config-file semantics, exit codes, and warnings.

### Important Symbols / Configuration Covered
- PO mechanics:
  - `msgid` (source English), `msgstr` (Danish translation), `#, fuzzy` markers, and `#~` obsolete entries.
  - XML placeholder tokens like `<_:option-1/>`, `<_:filename-1/>`, `<_:command-1/>` from DocBook/itstool pipelines.
- High-impact config/paths referenced in this chunk:
  - `/etc/default/useradd`, `/etc/skel`, `/etc/subuid`, `/etc/subgid` (implied by subid options), `/etc/suauth`
  - Hook directories: `/etc/shadow-maint/useradd-pre.d/*`, `useradd-post.d/*`, `userdel-pre.d/*`, `userdel-post.d/*`
- Security/account-management options discussed:
  - `su` env behavior (`--preserve-environment`, restricted shell behavior, PAM/env reset)
  - `useradd/usermod/userdel` account lifecycle options (`--create-home`, `--no-user-group`, `--uid`, `--groups`, SELinux mapping, subuid/subgid range add/remove)

### Dependencies
- Upstream source strings come from generated manpage XML outputs (`*.xml.out`, shown in `#:` references).
- Localization toolchain depends on gettext-compatible processing and XML-aware placeholder preservation (itstool-style tags visible in strings).
- Runtime documentation meaning depends on Shadow tools and system auth stack behavior (PAM/SELinux/NIS/LDAP references in text).

### Integration Role
This file supplies Danish localized manpage content in the Shadow package/doc build. It is documentation-only but operationally important for admins relying on localized guidance for privileged account operations.

### Risks
- Many entries in this chunk have empty `msgstr` or `fuzzy` status, so localization is incomplete or uncertain.
- Placeholder/tag corruption risk: translated strings must preserve XML placeholder structure exactly.
- Obsolete `#~` entries show historical option text; accidental reuse can reintroduce outdated guidance.
- Security-doc accuracy risk: mistranslation of options like `--preserve-environment`, `--remove`, `--selinux-user`, subid operations, or force-delete behavior can cause unsafe admin actions.

### Study Notes
- Treat this chunk as a “security/admin semantics” hotspot: most strings describe privileged account mutation behavior.
- Prioritize review of:
  - `fuzzy` entries around auth/env semantics
  - hook-script execution semantics (`*-pre.d/*`, `*-post.d/*`)
  - UID/GID/subuid/subgid and SELinux mapping text
- Validate translations with strict PO checks and placeholder consistency before considering coverage complete.
