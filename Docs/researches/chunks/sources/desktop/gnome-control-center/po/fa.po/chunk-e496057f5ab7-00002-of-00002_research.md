## `sources/desktop/gnome-control-center/po/fa.po` (chunk `e496057f5ab7-00002-of-00002`)

### Purpose
Persian (`fa`) localization catalog for GNOME Control Center UI text.  
This chunk covers many system panels (remote desktop/login, secure shell, users/fingerprint/password, universal access, Wacom, wellbeing, WWAN, shell/app metadata), including current and obsolete translations.

### Important symbols/configuration
- Gettext entry structure:
  - `msgid` / `msgstr`
  - contextual keys via `msgctxt`
  - pluralization via `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - format-sensitive entries marked `#, c-format`
- Source mapping comments (`#: path:line`) tie each string to exact UI code (`.blp`, `.c`, `.desktop.in`, `.gschema.xml`, policy files).
- Translator guidance comments appear for semantics and constraints (for example desktop search-term semicolon rules).
- Obsolete history entries (`#~ ...`) are present at the end; they are retained for reference, not active runtime strings.

### Dependencies
- GNU gettext/i18n pipeline in GNOME build.
- Upstream modules that consume these keys:
  - `panels/*` UI definitions and C handlers
  - desktop metadata (`*.desktop.in`, `metainfo`)
  - schema descriptions (`*.gschema.xml`)
  - policy/auth descriptions (`*.policy.in.in`)

### Integration role
This file is the Persian text layer for GNOME Settings.  
At runtime, translated strings are loaded by gettext and surfaced across panel UIs, help text, prompts, errors, accessibility labels, and policy/auth dialogs.

### Risks
- Format-string integrity risk: placeholders like `%s`, `%u`, `%1$u`, `%Id`, and date/time formats must stay exactly compatible with source.
- Markup risk: strings with XML/HTML-like tags (`<b>%s</b>`) must preserve valid tag structure.
- Search discoverability risk: translated search-term lists must preserve delimiter rules (semicolon-terminated token lists).
- Consistency/quality risk: visible lexical inconsistencies/typos can reduce UX quality and clarity.
- Because this is chunk 2/2, header-level locale metadata (for example plural-form rule definition) is not visible here and cannot be validated from this chunk alone.

### Study notes
- This chunk is dense in security- and auth-adjacent UX copy (remote access, SSH, user/password, SIM/PIN/PUK), which are high-impact for mistranslation.
- It also includes accessibility and wellbeing strings with many state labels; consistency of terminology is important for usability.
- Obsolete block is large; when auditing active UX text, separate active vs `#~` entries to avoid false positives.
