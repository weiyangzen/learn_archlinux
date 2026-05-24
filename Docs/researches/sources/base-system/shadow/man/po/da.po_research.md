# Research: sources/base-system/shadow/man/po/da.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/da.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/da.po/chunk-3640ed8be338-00001-of-00002_research.md` |
| 2 | 262144-355888 | `Docs/researches/chunks/sources/base-system/shadow/man/po/da.po/chunk-3640ed8be338-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3640ed8be338-00001-of-00002`

## `sources/base-system/shadow/man/po/da.po` (chunk 1 of 2)

### Purpose
Danish GNU gettext PO catalog for `shadow` manpages (`shadow-man`).  
It localizes text extracted from many generated manpage XML outputs (`*.xml.out`) for commands like `chage`, `passwd`, `groupadd`, `login`, etc.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: shadow-man`
  - `POT-Creation-Date: 2024-03-14`
  - `PO-Revision-Date: 2013-08-23` (very old vs template date)
  - `Last-Translator`, `Language-Team`, encoding fields.
- Translator convention comments at top (term normalization rules in Danish).
- `msgid`/`msgstr` pairs with many:
  - empty `msgstr ""` (untranslated entries),
  - translated Danish strings,
  - `#, fuzzy` markers (needs review).
- XML placeholder syntax in strings (`<_:command-1/>`, `<_:filename-1/>`, etc.) from `itstool` extraction; these must remain structurally correct.

### Dependencies
- Gettext tooling (`msgfmt`, `msgmerge`, PO workflow).
- `itstool`/DocBook extraction pipeline producing `*.xml.out` references.
- Shadow manpage build/install process consuming this catalog.

### Integration role
This file is the Danish localization layer for shadow-utils documentation.  
At build/install time, it maps upstream manpage source strings to Danish output while preserving XML placeholders and command option markup.

### Risks observed in this chunk
- Large translation drift risk: template is 2024, revision metadata is 2013.
- High unfinished/uncertain content volume (`msgstr ""`, `fuzzy`), so mixed-language docs are likely.
- Placeholder-heavy strings are fragile; mistranslation or reordering can break rendered manpage XML/formatting.
- Consistency risk across repeated security-sensitive terms/options (password aging, PAM, shadow/group files).
- This chunk is partial and ends mid-entry, so completeness cannot be assessed here.

### Study notes
- Prioritize auditing `fuzzy` and empty `msgstr` entries first.
- Validate placeholder integrity (`msgfmt --check` + PO lint).
- Review sections tied to auth/account policy (`passwd`, `chage`, `login.defs`, `pwck/pwconv`) for semantic precision.
- Compare repeated shared strings across commands to enforce consistent Danish terminology.

### Chunk 2: `chunk-3640ed8be338-00002-of-00002`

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
