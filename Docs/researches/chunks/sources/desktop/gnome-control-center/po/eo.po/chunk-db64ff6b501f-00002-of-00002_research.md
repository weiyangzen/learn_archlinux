## CHUNK Notes: `sources/desktop/gnome-control-center/po/eo.po` (bytes `262144-338663`)

### Purpose
This chunk is part of the Esperanto (`eo`) gettext catalog for GNOME Control Center, mapping English UI/error strings (`msgid`) to localized strings (`msgstr`) across multiple panels.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source-to-translation mapping.
- `msgctxt`: disambiguates identical source text by context (for example password hints, cursor-size labels, network mode).
- `msgid_plural` + indexed `msgstr[n]`: plural handling (e.g., tries left, pixels, input/output counts).
- `#, c-format`: string contains format specifiers (`%s`, `%d`, `%u`, `%ld`) that must be preserved.
- Source references (`#:`) point to implementation/UI files (`.c`, `.blp`, `.desktop.in`, `.gschema.xml`, etc.).
- Obsolete history entries use `#~` (and some `#, fuzzy` markers), indicating old/retired strings retained for translator history.

### Dependencies
- GNU gettext tooling and locale selection at runtime.
- String consumers across many modules:
  - Users/password flows (`pw-utils.c`, `run-passwd.c`, `user-utils.c`)
  - Universal Access pages (`cc-ua-*.blp/.c`)
  - Wacom settings
  - Wellbeing/screen-time UI and chart accessibility text
  - WWAN/mobile network dialogs/errors
  - Shell/app metadata and settings schemas
  - `subprojects/gvc` mixer strings

### Integration Role
- Provides end-user Esperanto UX text for settings panels, dialogs, validation errors, and accessibility descriptions.
- Preserves translator comments/instructions critical to UI behavior (search keywords, semicolon formatting, accessibility narration, shortcut labels).

### Risks
- Format-string mismatch risk (`c-format` placeholders reordered/dropped).
- Mnemonic conflicts from `_` accelerators in translated labels.
- Plural-form correctness risk for Esperanto grammatical forms.
- Markup sensitivity (`<b>…</b>`) in error messages.
- Semantic drift in security-sensitive strings (password/SIM lock errors) can mislead users.
- Obsolete/fuzzy entries can cause confusion during maintenance if accidentally reintroduced.

### Study Notes
- This chunk heavily covers accessibility, Wacom, wellbeing, and WWAN domains; useful for tracing localization impact of those panels.
- Includes accessibility-facing narrative strings (chart descriptions, visual alerts), so translation quality affects assistive technology output, not just labels.
- Search-term entries in `.desktop.in` are intentionally semicolon-delimited and must keep delimiter structure intact.
