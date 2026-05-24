# Research: sources/base-system/shadow/man/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/zh_CN.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/zh_CN.po/chunk-b18c931c2290-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/shadow/man/po/zh_CN.po/chunk-b18c931c2290-00002-of-00003_research.md` |
| 3 | 524288-562576 | `Docs/researches/chunks/sources/base-system/shadow/man/po/zh_CN.po/chunk-b18c931c2290-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b18c931c2290-00001-of-00003`

## File: `sources/base-system/shadow/man/po/zh_CN.po` (chunk `00001/00003`)

### Purpose
- Simplified Chinese gettext PO catalog for `shadow-utils` man pages.
- Maps English man-page source strings (`msgid`) to Chinese translations (`msgstr`) for many commands/files (`chage`, `passwd`, `groupadd`, `login.defs`, etc.).

### Important symbols/configuration surfaced in this chunk
- PO metadata: `Project-Id-Version`, `POT-Creation-Date: 2024-03-14`, `PO-Revision-Date: 2013-08-23`, `Plural-Forms: nplurals=1`.
- Many entries are marked `#, fuzzy` (translation needs review).
- Numerous untranslated entries (`msgstr ""`).
- XML/itstool placeholders appear heavily (for example `<_:command-1/>`, `<_:filename-1/>`), so translation correctness depends on preserving placeholder structure.
- Security/config-related terms documented in strings include:
  - `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `SHA_CRYPT_MIN_ROUNDS`, `SHA_CRYPT_MAX_ROUNDS`, `BCRYPT_*`, `YESCRYPT_COST_FACTOR`
  - `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`
  - `UID_MIN/MAX`, `GID_MIN/MAX`, `SYS_UID_*`, `SYS_GID_*`, `USERGROUPS_ENAB`, `LASTLOG_UID_MAX`, etc.

### Dependencies and integration role
- References (`#: ...xml.out:line`) show extraction from generated manpage XML outputs via `itstool`/gettext workflow.
- This file feeds localized manpage generation for shadow docs; output quality directly depends on PO completeness and placeholder integrity.
- Tied to command docs that interact with `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/login.defs`, PAM configs.

### Risks
- Large age gap between template date (2024) and translation revision date (2013) suggests staleness.
- Fuzzy/untranslated strings can produce mixed-language or misleading admin documentation.
- Placeholder corruption risk is high; malformed placeholders can break rendering or semantic links in generated man pages.
- Security guidance text (password policy, account locking, auth behavior) being outdated/inaccurate could cause operational mistakes.

### Study notes
- Prioritize audit of `#, fuzzy` and empty `msgstr` entries for security-sensitive commands (`passwd`, `chage`, `login`, `group*`, `newusers`).
- Validate placeholder/token preservation mechanically before merge (`msgfmt --check-format` style checks and itstool validation in project pipeline).
- Compare changed upstream `msgid` text against existing Chinese entries to identify semantic drift, not just missing translations.
- This chunk is only the first part of the file; final conclusions on coverage should wait until chunks 2/3 and 3/3 are reviewed.

### Chunk 2: `chunk-b18c931c2290-00002-of-00003`

## `sources/base-system/shadow/man/po/zh_CN.po` (CHUNK `262144-524288`)

### Purpose
This chunk is part of the Simplified Chinese gettext catalog for `shadow` manpages. It localizes admin/security docs for account, password, group, and auth tooling (`su`, `useradd`, `usermod`, `userdel`, `pwck`, `pwconv`, `vipw`, `shadow(3|5)`, etc.).

### Important symbols / configuration seen
- PO structure: `msgid` / `msgstr`, source refs via `#:` (e.g., `su.1.xml.out:...`).
- Translation state markers:
  - `#, fuzzy` (needs review)
  - empty `msgstr ""` (untranslated)
  - `#~` obsolete entries (old/deleted upstream strings kept for history).
- XML/itstool placeholders embedded in strings:
  - `<_:.../>`, `<option>`, `<filename>`, `<citerefentry>`, etc.
- High-impact config/options documented in text:
  - `/etc/login.defs`, `/etc/default/useradd`, `/etc/shadow`, `/etc/passwd`, `/etc/suauth`
  - options like `--login`, `--preserve-environment`, `-D`, `-G`, `-m`, `-Z`, subuid/subgid flags.

### Dependencies
- gettext tooling (`msgfmt`, PO parsers).
- itstool/XML manpage generation pipeline (`*.xml.out` references indicate generated DocBook/XML sources).
- `shadow` docs build/install flow for localized manpages.

### Integration role
Acts as the zh_CN documentation layer for the shadow suite: translated strings are compiled and surfaced in localized man pages, directly affecting operator understanding of account-security behavior.

### Risks
- `fuzzy`/untranslated entries in security-sensitive docs can mislead admins.
- Placeholder/tag mismatch (`<_:.../>` count/order) can break rendering or produce malformed man output.
- Obsolete (`#~`) history indicates upstream drift; untranslated new semantics may lag.
- Wording errors around auth/account-locking options (`su`, `usermod`, `userdel`) can cause operational mistakes.

### Study notes
- Prioritize review of `fuzzy` entries in `su.1`, `useradd.8`, `usermod.8`, `pwck.8`, `pwconv.8`.
- Validate placeholder integrity (`msgid` vs `msgstr`) before merge.
- Run strict PO checks (`msgfmt --check`) and spot-check rendered manpages for option semantics and exit-code sections.

### Chunk 3: `chunk-b18c931c2290-00003-of-00003`

### Chunk: `sources/base-system/shadow/man/po/zh_CN.po` (bytes `524288-562576`)

**Purpose**
- This chunk is the tail of a Chinese (`zh_CN`) gettext PO catalog for `shadow` man pages.
- It is dominated by **obsolete translation entries** (`#~ msgid` / `#~ msgstr`) and some `#, fuzzy` markers, indicating historical strings kept for translator context rather than active output.

**Important symbols / configuration seen**
- PO mechanics:
  - `msgid` / `msgstr` pairs
  - `#~` obsolete entries
  - `#, fuzzy` uncertain/outdated translations
- Embedded DocBook/man XML fragments in strings:
  - `<citerefentry>`, `<refentrytitle>`, `<manvolnum>`, `<option>`, `<replaceable>`, `<phrase condition="...">`
- Feature/config condition tags inside strings:
  - `gshadow`, `no_gshadow`, `no_pam`, `tcb`
- Security/account config terms referenced:
  - `/etc/login.defs`, `GID_MIN`, `GID_MAX`, `SYS_GID_MIN`, `SYS_GID_MAX`, `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`

**Dependencies**
- Gettext tooling and PO parsing behavior (especially handling of obsolete/fuzzy entries).
- Upstream `shadow` manpage DocBook/XML source structure.
- System account/group config files referenced in docs (`/etc/group`, `/etc/gshadow`, `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`).

**Integration role**
- Provides localized zh_CN text for many `shadow` command manuals (e.g., `groupadd/groupmod/groupdel/groupmems/gpasswd/grpck`, `chpasswd/chgpasswd/chage/chfn/chsh`, `faillog`, `expiry`).
- Because entries here are mostly obsolete, this chunk is mainly **translation history/maintenance context**, not necessarily current shipped strings.

**Risks**
- High stale-doc risk: many entries are obsolete/fuzzy; outdated guidance can persist unnoticed.
- Semantic mismatch risk: at least one fuzzy region shows legacy `pwck` translation text under a `grpck` msgid pattern, suggesting copy-forward drift.
- Security guidance drift risk: legacy crypto mentions (`DES`, `MD5`) may be historically accurate but operationally obsolete if surfaced incorrectly.

**Study notes**
- Prioritize auditing **non-`#~` active entries** elsewhere in the file; treat this chunk as historical context.
- For localization quality, compare fuzzy/obsolete strings against current upstream man sources before reusing.
- Pay special attention to condition-tagged text (`gshadow`/`no_pam`/`tcb`) since build-time feature flags alter final rendered documentation.
