# Research: sources/base-system/shadow/man/po/pl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/pl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/pl.po/chunk-daacd808af84-00001-of-00002_research.md` |
| 2 | 262144-453735 | `Docs/researches/chunks/sources/base-system/shadow/man/po/pl.po/chunk-daacd808af84-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-daacd808af84-00001-of-00002`

## CHUNK: `sources/base-system/shadow/man/po/pl.po` (bytes 0–262144)

### Purpose
This is a GNU gettext PO translation catalog for **Polish man pages** in `shadow-utils`.  
It maps English `msgid` strings (from many manpage XML sources) to Polish `msgstr` strings.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: man pages for shadow 4.0.16`
  - `POT-Creation-Date: 2024-03-14`
  - `PO-Revision-Date: 2013-08-23`
  - `Language: pl`, `charset=UTF-8`
- Source references (`#:`) point to extracted XML outputs, e.g. `chage.1.xml.out`, `passwd.1.xml.out`, etc.
- Structural annotations from `itstool`:
  - comments like `#. (itstool) path: refsect1/para`
  - inline placeholders like `<_:command-1/>`, `<_:replaceable-1/>`
- Translation state markers:
  - `#, fuzzy` indicates uncertain/outdated translation entries.
  - Many `msgstr ""` entries are untranslated.

### Dependencies
- gettext PO workflow (`msgid`/`msgstr`, fuzzy handling).
- `itstool`/XML doc extraction conventions (placeholder tokens and path comments).
- Upstream `shadow` manpage sources (multiple command docs aggregated into one catalog).

### Integration role
- Serves as localization input for building Polish man pages of `shadow-utils`.
- Bridges upstream manpage XML content to localized runtime docs for system/admin commands (`chage`, `passwd`, `useradd`, `groupadd`, etc.).
- Includes security/account-management documentation text, option descriptions, and file references (`/etc/shadow`, `/etc/login.defs`, etc.).

### Risks observed in this chunk
- **Staleness risk:** POT is 2024, but PO revision is 2013; likely many outdated translations.
- **Coverage risk:** many empty `msgstr` values mean untranslated content.
- **Quality risk:** many `fuzzy` entries may ship semi-invalid or legacy wording.
- **Formatting risk:** placeholder-heavy strings (`<_:.../>`) can break output if translated incorrectly.
- **Operational risk:** mistranslated security/account policy text may mislead admins.

### Study notes
- This chunk spans many command manuals, not just one page; changes here can affect broad doc surface.
- Placeholder migration (from classic DocBook tags to `<_:.../>`) is visible; translators must preserve token structure exactly.
- Chunk ends mid-entry (truncated near `shadow.3`/`lckpwdf` text), so final assessment should be completed after reviewing chunk 2.

### Chunk 2: `chunk-daacd808af84-00002-of-00002`

## Chunk Notes: `sources/base-system/shadow/man/po/pl.po` (chunk 2/2)

- **Purpose**: This is a Polish gettext catalog for Shadow suite manpages. It maps English doc strings (`msgid`) to Polish translations (`msgstr`) for account/auth tools and file formats.

- **What this chunk covers**: Mainly entries for `shadow(3|5)`, `sg(1)`, `su(1)`, `suauth(5)`, `useradd(8)`, `userdel(8)`, `usermod(8)`, and `vipw/vigr(8)`, including option semantics, exit codes, environment behavior, and account-aging rules.

- **Important symbols/configuration surfaced in docs**:
  - Account/password data files: `/etc/shadow`, `/etc/shadow-`, `/etc/default/useradd`, `/etc/skel`, `/etc/suauth`.
  - Policy/config keys: `ENV_PATH`, `ENV_SUPATH`, `ENV_TZ`, `ENV_HZ`, `MAIL_DIR`, `MAIL_FILE`, `LOG_INIT`, `CREATE_HOME`, `GROUPS`, `HOME`, `EXPIRE`, `UMASK`, `SUB_UID_*`, `SUB_GID_*`.
  - Hook paths: `/etc/shadow-maint/useradd-pre.d/*`, `useradd-post.d/*`, `userdel-pre.d/*`, `userdel-post.d/*`.
  - SELinux integration mentions (`--selinux-user`, `--selinux-range`, `semanage`).

- **Dependencies and format constraints**:
  - Depends on gettext PO conventions (`msgid/msgstr`, `#, fuzzy`, `#~` obsolete entries).
  - References generated XML manpage sources via `#: *.xml.out`.
  - Uses inline XML placeholder tokens like `<_:option-1/>`; these must remain structurally correct in translations.

- **Integration role**:
  - Feeds localized manpage build/install for Polish docs in Shadow.
  - Couples directly to upstream option names and behavior docs; when CLI/options change, this PO must track those strings to keep localized help accurate.

- **Risks observed in this chunk**:
  - Many untranslated entries (`msgstr ""`) and fuzzy entries can ship partial English or stale Polish text.
  - Security/ops-sensitive docs (`su`, `suauth`, account expiry, password aging, forced deletion) are high-risk for mistranslation.
  - Placeholder-heavy strings are fragile; malformed token order can break rendering or meaning.
  - Large block of `#~` obsolete translations indicates drift between current docs and historical translations.

- **Study notes**:
  - Prioritize review of `su(1)` environment/reset semantics and `useradd/usermod/userdel` lifecycle options, especially SELinux/subuid/subgid and run-parts hooks.
  - Validate fuzzy translations where option semantics changed (`--login`, `--preserve-environment`, `--no-user-group`, subids flags).
  - Treat this file as documentation data, not code logic; correctness here impacts operator behavior and security posture.
