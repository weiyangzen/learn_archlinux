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
