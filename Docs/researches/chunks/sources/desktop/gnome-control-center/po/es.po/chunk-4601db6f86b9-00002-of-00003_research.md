### `sources/desktop/gnome-control-center/po/es.po` (chunk `262144-524288`)

**Purpose**
- Spanish (`es`) localization catalog for GNOME Control Center.
- This chunk mainly covers UI text for: Users, Universal Access, Wacom, Wellbeing, WWAN/mobile network, shell/app metadata, and some GVC audio strings.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source English and Spanish translation.
- `msgctxt`: disambiguation for same English text in different contexts (e.g., password mode, cursor size, shortcuts dialog).
- `msgid_plural` + `msgstr[0]/[1]`: plural handling (critical for counts/tries/chars/pixels).
- `#, c-format`: indicates printf-style placeholders must be preserved and ordered correctly (`%s`, `%u`, `%ld`, etc.).
- Translator comments (`Translators:`) define constraints like semicolon-terminated search keywords.
- Keyboard mnemonic markers (`_`) appear in labels and must remain unique/usable per dialog.
- Obsolete/fuzzy history entries (`#, fuzzy`, `#~`) at the end are legacy strings not active at runtime but useful for translation history.

**Dependencies and integration role**
- Consumed by gettext/libintl at runtime from GNOME Control Center modules.
- Mapped to source references (`panels/...`, `shell/...`, `subprojects/gvc/...`) so UI code resolves localized strings by `msgid`(+context).
- Tightly coupled to UI behavior where formatting/shortcuts/search tokens matter (desktop files, policy prompts, dialog actions).

**Risks observed in this chunk**
- Placeholder or plural mistakes would break runtime formatting or show wrong grammar.
- Mnemonic (`_`) collisions/misplacement can reduce keyboard accessibility.
- Search keyword lists show possible quality issues (typos/format anomalies), which can reduce settings discoverability.
- Some visible translation quality inconsistencies/typos suggest potential UX polish issues.

**Study notes**
- Treat this file as localization data, not logic, but it is behavior-impacting in UX/accessibility/search.
- When updating source strings, re-check: `c-format` placeholders, `msgctxt`, plural forms, mnemonic underscores, and desktop search-term semicolon rules.
- For QA, prioritize panels in this chunk with heavy user-facing/error messaging (Users, WWAN, Universal Access).
