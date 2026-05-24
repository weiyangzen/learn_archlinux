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
