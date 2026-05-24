# Research: sources/base-system/shadow/man/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/fr.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/fr.po/chunk-1cbe29576908-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/shadow/man/po/fr.po/chunk-1cbe29576908-00002-of-00003_research.md` |
| 3 | 524288-655791 | `Docs/researches/chunks/sources/base-system/shadow/man/po/fr.po/chunk-1cbe29576908-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1cbe29576908-00001-of-00003`

## `sources/base-system/shadow/man/po/fr.po` (chunk 1/3)  

- **Purpose**: French gettext catalog for `shadow-utils` man pages. It localizes command docs (`chage`, `chpasswd`, `groupadd`, `login`, etc.) and related config/file-format manpages (`login.defs(5)`, `gshadow(5)`, `limits(5)`, etc.).
- **Chunk scope**: Header plus a large set of entries for many manpages, ending mid-section in `login.defs.5` cross-references.

### Important symbols/configuration
- PO metadata:
  - `Project-Id-Version: shadow-man-pages 4.0.18`
  - `POT-Creation-Date: 2024-03-14`
  - `PO-Revision-Date: 2019-01-30` (notably older than POT date)
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Core gettext structure: `msgid` (source), `msgstr` (French translation), translator comments, source refs like `#: chage.1.xml.out:...`.
- Many entries are marked `#, fuzzy`, indicating uncertain/outdated translations.
- XML placeholder tokens appear in many msgids, e.g. `<_:command-1/>`, `<_:option-2/>`; these must be preserved exactly in translations.
- Some msgstr are empty (`msgstr ""`) for newer strings/version data.

### Dependencies
- Gettext toolchain (`msgmerge`, `msgfmt`, PO parsing rules).
- `itstool`/DocBook-derived extraction (seen from `(itstool) path:` and `*.xml.out` references).
- Shadow manpage build/install pipeline that consumes localized PO catalogs.

### Integration role
- Acts as a shared localization layer across many shadow manpages, so one catalog update impacts a broad documentation surface.
- Provides user-facing guidance for account/password/group management and security policy docs on French systems.

### Risks
- **Staleness drift**: POT is 2024 while revision is 2019; likely untranslated or outdated segments.
- **Fuzzy carryover**: fuzzy entries can ship imprecise wording, especially risky for auth/security commands.
- **Placeholder integrity risk**: any malformed `<_:.../>` token can break rendered manpage structure.
- **Partial localization**: empty `msgstr` leads to mixed-language docs and inconsistent UX.
- **Operational misunderstanding risk**: mistranslation of flags/options (`--root`, `--prefix`, password aging semantics) can cause admin mistakes.

### Study notes
- Prioritize auditing `fuzzy` + empty translations in security-sensitive pages (`login`, `passwd`, `chage`, `group*` tools).
- Validate catalog mechanically with strict checks (format placeholders/XML token safety) before merge.
- In later chunks, check consistency of terminology for account lifecycle, auth backends (PAM/NIS/LDAP), and file paths (`/etc/*`, `/var/log/*`).

### Chunk 2: `chunk-1cbe29576908-00002-of-00003`

## `sources/base-system/shadow/man/po/fr.po` (chunk `00002/00003`)

### Purpose
French gettext catalog for `shadow` manpages. This chunk is heavily focused on account/password administration docs (`login.defs`, `passwd`, `newusers`, `pwck/pwconv`, `su`, `useradd/usermod/userdel`, `vipw`, `suauth`, etc.), mapping upstream English `msgid` text to French `msgstr`.

### Important symbols and configuration surfaced in this chunk
- Gettext markers: `msgid`, `msgstr`, `#, fuzzy`, obsolete entries `#~`.
- XML/itstool placeholder tokens: `<_:phrase-1/>`, `<_:option-1/>`, `<_:filename-1/>`, etc.
- Security/config knobs repeatedly referenced from manpages:
  - `/etc/login.defs` variables (`ENCRYPT_METHOD`, `BCRYPT_MAX_ROUNDS`, `SHA_CRYPT_*`, `YESCRYPT_COST_FACTOR`, `UID/GID` ranges, `CREATE_HOME`, `USERGROUPS_ENAB`, `ENV_*`, `MAIL_*`, `USE_TCB`, etc.).
  - PAM integration references (`/etc/pam.d/*`, “handled by PAM” notes).
  - Core account DB files (`/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/subuid`, `/etc/subgid`).
- CLI option coverage expanded/newer forms visible in strings (`--stdin`, `--repository`, `--add-subids-for-system`, SELinux flags, run-parts hooks under `/etc/shadow-maint/*`).

### Dependencies
- Translation/build toolchain: gettext + itstool + DocBook/XML-derived `.xml.out` sources.
- Semantic dependency on upstream `shadow` manpage text: string changes in English require synchronized French updates.
- Runtime conceptual dependency: PAM/NIS/LDAP/SELinux behavior described by docs (not implemented here, but documented here).

### Integration role
This file is a localization layer in the documentation pipeline. It does not change program behavior directly, but it shapes operator understanding of security-sensitive account-management commands in French locales.

### Risks in this chunk
- Many `fuzzy` and empty `msgstr` entries indicate incomplete or potentially stale translations.
- Placeholder-heavy strings risk formatting/substitution breakage if token order or count is wrong.
- Security-critical wording (password lock/expire semantics, UID/GID ranges, PAM/TCB caveats) can be mistranslated and cause operational mistakes.
- Obsolete `#~` entries suggest churn; risk of outdated guidance persisting during maintenance.
- Date/epoch semantics (e.g., 1970-based fields) must stay precise to avoid admin misinterpretation.

### Study notes
- Prioritize QA on `fuzzy` entries touching auth/account lifecycle (`passwd`, `su`, `useradd/usermod/userdel`, `pwconv/pwck`).
- Validate placeholder integrity with `msgfmt --check-format` and translation linting.
- Cross-check security-relevant strings against current upstream manpage revisions before release.
- Review untranslated/empty `msgstr` blocks for user-visible gaps in French manpages.

### Chunk 3: `chunk-1cbe29576908-00003-of-00003`

## `sources/base-system/shadow/man/po/fr.po` (chunk `chunk-1cbe29576908-00003-of-00003`)

- **Purpose**: French gettext catalog content for `shadow` man pages; this chunk is dominated by `#~` obsolete/deactivated translation entries, mostly historical documentation text for account/group/password tooling.
- **Important symbols/configuration surfaced**: Extensive option/config vocabulary for `useradd/userdel/usermod`, `groupadd/groupdel/groupmod/groupmems/gpasswd/grpck`, `passwd/chpasswd/chage/newusers`, `login/su/sg`, `pwconv/pwck` families; key config names include `USERDEL_CMD`, `USERGROUPS_ENAB`, `UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_UID/GID_*`, `UMASK`, `PASS_*`, `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `SHA_CRYPT_MIN_ROUNDS`, `SHA_CRYPT_MAX_ROUNDS`, plus condition-tagged tokens like `no_pam`, `gshadow`, `subids`, `tcb`.
- **Dependencies**: PO/gettext workflow and manpage source markup conventions (DocBook-like tags such as `citerefentry`, `replaceable`, `phrase condition=...`); semantic coupling to `shadow` command set and documented files like `/etc/login.defs`, `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`.
- **Integration role**: Localization layer for rendered French man documentation in the `shadow` package; because entries are marked `#~`, this chunk mainly represents removed/legacy strings retained for translator history rather than active output.
- **Risks**: High drift risk if obsolete strings are mistaken for current behavior; contains legacy security guidance/algorithms (e.g., DES/MD5 mentions) that may be outdated; translation correctness issues can mislead admins on sensitive auth/account operations.
- **Study notes**: Treat this chunk as archival context, not authoritative current docs; when researching behavior, prioritize non-obsolete msgids and upstream man sources, then compare `fr.po` active entries for localization gaps; note translator credits and historical maintenance lineage at the end.
