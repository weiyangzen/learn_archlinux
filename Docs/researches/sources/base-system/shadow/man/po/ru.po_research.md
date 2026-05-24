# Research: sources/base-system/shadow/man/po/ru.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/ru.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/ru.po/chunk-8b128bf84c92-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/shadow/man/po/ru.po/chunk-8b128bf84c92-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/shadow/man/po/ru.po/chunk-8b128bf84c92-00003-of-00004_research.md` |
| 4 | 786432-821035 | `Docs/researches/chunks/sources/base-system/shadow/man/po/ru.po/chunk-8b128bf84c92-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b128bf84c92-00001-of-00004`

## `sources/base-system/shadow/man/po/ru.po` (chunk `0-262144`) Research Notes

### Purpose
This chunk is the beginning of a GNU gettext `.po` localization file for Russian man pages in `shadow-utils`.  
It maps English manpage source strings (`msgid`) to Russian translations (`msgstr`) for many commands (`chage`, `chfn`, `chpasswd`, `groupadd`, `grpck`, `lastlog`, `limits`, etc.).

### Important symbols/configuration
- File header metadata:
  - `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ru`
  - `Plural-Forms: nplurals=3; ...` (Russian plural rules)
- Core PO constructs:
  - `msgid` / `msgstr`
  - translator flags like `#, fuzzy`
- XML extraction traces:
  - comments like `#. (itstool) path: ...`
  - source refs like `#: chage.1.xml.out:...`
- Inline placeholder tokens in newer strings:
  - `<_:command-1/>`, `<_:option-1/>`, etc. (must stay structurally consistent with source)
- Content includes many config/file names and policy keys documented for users:
  - `/etc/login.defs`, `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/var/log/faillog`, `/var/log/lastlog`
  - keys/options such as `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `YESCRYPT_COST_FACTOR`, `SHA_CRYPT_*`, `USERGROUPS_ENAB`

### Dependencies
- Depends on gettext PO toolchain (`msgfmt`, merge/update flow) and `itstool`/DocBook extraction pipeline.
- Depends on upstream man XML outputs (`*.xml.out`) as referenced in comments.
- Runtime dependency is indirect: localized manpage display on systems with Russian locale and installed translated docs.

### Integration role
- Acts as documentation-localization data, not executable logic.
- Feeds manpage build/install pipeline for the `shadow` package in this repo tree.
- Keeps Russian docs aligned with upstream option/behavior changes in account/group/password tooling.

### Risks
- Staleness risk: header shows old `PO-Revision-Date` (2013) while strings include much newer content/options.
- Quality risk from many `fuzzy` entries and empty `msgstr` values (likely partial/outdated translation coverage).
- Structural risk: placeholder-style XML tokens (`<_:.../>`) can break rendering/meaning if mistranslated or reordered incorrectly.
- Security-doc risk: mistranslations in password/account policy sections can cause operator misconfiguration.

### Study notes
- Prioritize audit of `fuzzy` + empty translations first.
- Verify placeholder integrity (`msgid` token set vs `msgstr` token set).
- Focus validation on security-sensitive sections: password hashing methods, PAM behavior, account expiry, group management, and lockout semantics.
- Because this is chunk `1/4`, full-file conclusions (coverage stats, consistency) require remaining chunks.

### Chunk 2: `chunk-8b128bf84c92-00002-of-00004`

## `sources/base-system/shadow/man/po/ru.po` (chunk 2/4)

### Purpose
This chunk is part of the Russian gettext catalog for Shadow suite manpages. It maps English `msgid` strings from generated man XML (`*.xml.out`) to Russian `msgstr` translations.

### Important symbols/configuration seen in this chunk
- Gettext structure: `msgid`, `msgstr`, translator comments, source refs (`#: login.1.xml.out:...`), and `#, fuzzy` markers.
- XML/itstool placeholders inside strings:
  - New-style placeholders like `<_:command-1/>`, `<_:filename-1/>`, `<_:option-1/>`
  - Inline semantic tags preserved in translation (`<emphasis>`, `<filename>`, `<envar>`, etc.)
- Heavy coverage of security/account docs and config knobs, including:
  - `login.defs` keys (e.g., `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`, `USE_TCB`, `ENCRYPT_METHOD`, `UID/GID` ranges, `CREATE_HOME`, `ENV_PATH`, `ENV_SUPATH`, etc.)
  - Account/auth files: `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`, `/etc/pam.d/*`, `/etc/porttime`, `/var/run/utmp`, `/var/log/wtmp`, etc.
  - Commands/manpages: `login`, `su`, `passwd`, `useradd`, `newusers`, `pwck`, `pwconv`, `shadow(3)/(5)`, `suauth`, `porttime`, `nologin`.

### Dependencies
- GNU gettext PO toolchain.
- `itstool`/DocBook manpage generation flow (evidenced by `*.xml.out` and placeholder style).
- Shadow man source/man build system and localization install path for `ru` locale.

### Integration role
This file is a localization layer, not executable logic. At build/install time it feeds translated manpages/help text, especially for administrative/security tools where terminology precision matters.

### Risks in this chunk
- Many `#, fuzzy` entries indicate potentially stale or partially migrated translations.
- Mixed placeholder generations (`<placeholder-1/>` vs `<_:.../>`) suggest ongoing template migration; mistranslation can break markup rendering.
- Some `msgstr` are empty while `msgid` exists (untranslated output risk).
- Security-sensitive wording (password expiry/lock semantics, account disable behavior, date epochs) can be misread if translation drifts from source meaning.

### Study notes
- Treat this chunk as documentation-data QA work:
  1. Prioritize resolving `fuzzy` entries in auth/security manpages (`login`, `su`, `passwd`, `shadow`, `pw*`).
  2. Validate all placeholder/tag preservation mechanically.
  3. Check semantic consistency for lock/expire/inactive distinctions.
  4. Track untranslated `msgstr ""` entries and complete high-impact ones first.

### Chunk 3: `chunk-8b128bf84c92-00003-of-00004`

## CHUNK: `sources/base-system/shadow/man/po/ru.po` (bytes 524288–786432)

### Purpose
This chunk is part of the Russian gettext catalog for Shadow man pages. It localizes documentation text for account-management tools, mainly `useradd`, `userdel`, `usermod`, and `vipw`/`vigr`.

### Important symbols/configuration
- `msgid` / `msgstr`: source English strings and Russian translations.
- `#, fuzzy`: translation marked as needing review (possibly stale/inexact).
- Empty `msgstr ""`: untranslated entries still pending.
- `#:` references like `useradd.8.xml.out:...`: links each message to generated XML manpage sources.
- Inline placeholders like `<_:option-1/>`, `<_:filename-2/>`: XML/itstool placeholder tokens that must be preserved exactly.
- `#~ msgid` / `#~ msgstr`: obsolete (historical) translation entries retained by gettext.

### Dependencies
- Gettext PO workflow (`msgfmt`, merge/update cycle).
- `itstool`/DocBook XML pipeline (placeholder-tagged message extraction).
- Upstream Shadow manpage XML (`*.8.xml.out`) for `useradd/usermod/userdel/vipw`.
- Feature domains referenced by text: SELinux (`semanage`), subordinate IDs (`subuid/subgid`), PAM/local passwd/shadow files, NIS/LDAP behavior.

### Integration role
This file feeds localized manpage builds for Russian docs in Shadow. It is documentation-only but operationally important for admin guidance: option semantics, warnings, defaults, exit reasons, and file paths shown to users.

### Risks
- High volume of `fuzzy` and empty translations can produce inconsistent or partially untranslated RU manpages.
- Security-sensitive wording (password visibility on CLI, force-delete behavior, SELinux mapping, non-unique UID/GID semantics) may drift from source if fuzzy strings are not reviewed.
- Placeholder token mistakes (`<_:.../>`) can break formatting/rendering or misplace option/file references.
- Obsolete `#~` blocks are not active output, but increase maintenance noise and can confuse reviewers during updates.

### Study notes
- Prioritize review of fuzzy/untranslated entries around:
  - `--uid/-o`, `--move-home`, `--selinux-user/--selinux-range`
  - subordinate ID range operations (`--add-subuids`, `--del-subuids`, `--add-subgids`, `--del-subgids`)
  - `useradd/userdel` hook dirs (`/etc/shadow-maint/*-pre.d/*`, `*-post.d/*`)
- Validate that new option names and semantics in `msgid` match RU text (several strings show recent upstream rewrites).
- Run translation QA focused on placeholder integrity and fuzzy resolution before release.

### Chunk 4: `chunk-8b128bf84c92-00004-of-00004`

### `sources/base-system/shadow/man/po/ru.po` (chunk `8b128bf84c92-00004-of-00004`)

- **Purpose**
  - Russian gettext catalog content for `shadow` manpages, specifically a tail section dominated by **obsolete entries** (`#~`) and some **fuzzy** flags.
  - Acts mainly as translation history/memory rather than active strings in this chunk.

- **Important symbols / configuration**
  - `msgid` / `msgstr`: source/translated units.
  - `#~`: obsolete message (kept, not actively used in normal builds).
  - `#, fuzzy`: translation marked uncertain/outdated.
  - Embedded DocBook/man markup appears throughout: `<command>`, `<option>`, `<replaceable>`, `<citerefentry>`, `<manvolnum>`.
  - Content references account/group/password semantics (`UID_MIN/UID_MAX`, GID handling, `/etc/group`, `/etc/gshadow`, `/etc/skel`, password aging fields, faillog behavior).

- **Dependencies**
  - GNU gettext tooling/parsers (`msgfmt`, PO workflow).
  - Upstream `shadow` manpage XML/DocBook source structure (markup fidelity required).
  - Manpage ecosystem references (`crypt(3)`, `pam(7)`, `useradd/usermod/userdel`, `grpck`, `pwconv`, etc.).

- **Integration role**
  - Provides Russian localization text for documentation of low-level account-management utilities.
  - In this final chunk, primarily preserves legacy strings and prior translations that may be reused during future l10n updates.

- **Risks / quality concerns**
  - Obsolete + fuzzy strings can hide drift between current manpages and translated guidance.
  - Security-sensitive wording may be stale (examples mention DES/MD5-era password notes).
  - Markup/link mismatches are visible in places (e.g., inconsistent `manvolnum` expectations), which can cause formatting or semantic errors if reactivated.
  - Option semantics in legacy strings (`-K`, `-M`, `-R`, etc.) may no longer match current command behavior.

- **Study notes**
  - Treat this chunk as **historical l10n residue**, not authoritative active docs without checking non-obsolete entries.
  - If curating translation quality, prioritize:
    1. resolving `fuzzy` items still active outside `#~`,
    2. validating security/account-management text against current upstream manpages,
    3. checking DocBook tag integrity before compilation.
