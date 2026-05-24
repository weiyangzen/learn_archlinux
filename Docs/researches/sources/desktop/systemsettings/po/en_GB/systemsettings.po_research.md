# Research: sources/desktop/systemsettings/po/en_GB/systemsettings.po

Source group: `group-017569-e99c1e8bb6d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/en_GB/systemsettings.po`

### Purpose
British English (`en_GB`) localization catalog for KDE System Settings / Info Center UI strings. It maps source `msgid` text to locale-specific wording (notably UK spellings like “Centre”, “Centralised”).

### Important Symbols and Configuration
- PO header metadata defines catalog identity and behavior:
  - `Project-Id-Version: systemsettings`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2024-08-24`
- `msgctxt` is used for disambiguation (e.g., translator identity fields, button context).
- Source references (`#: app/...`, `app/qml/...`, `runner/...`) tie each string to code/UI locations.
- Flags/status markers:
  - `#, fuzzy` indicates uncertain/outdated translation state.
  - Empty `msgstr ""` entries indicate untranslated strings.
  - `#~` entries are obsolete historical translations retained for reference.

### Dependencies
- Depends on KDE i18n tooling and runtime string extraction/lookup (PO-based localization flow).
- Coupled to UI/backend string emitters across:
  - C++ sources (`app/main.cpp`, `ModuleView.cpp`, `SettingsBase.cpp`, etc.)
  - QML UI files
  - KRunner plugin (`systemsettingsrunner.cpp`).

### Integration Role
- Provides locale-specific UI text at runtime when `en_GB` is active.
- Ensures CLI/help text, dialog prompts, and settings labels are regionally adapted while preserving placeholders (`%1`) and formatting/newlines.

### Risks
- Catalog freshness gap: POT is dated 2026-04-25 while PO revision is 2024-08-24, suggesting potential drift.
- At least two active untranslated entries (`Scrollable area`, `Show Inapplicable Pages`) may fall back to source text.
- A fuzzy entry (`Back` with context) may need confirmation.
- Formatting-sensitive strings (`%1`, multiline prompts) can break UX if altered incorrectly.

### Study Notes
- Prioritize clearing `fuzzy` and empty `msgstr` entries, then revalidate with localization QA.
- Verify placeholder and punctuation fidelity (`%1`, ellipsis `…`, newline-preserving prompts).
- Obsolete (`#~`) block is useful for historical intent but not runtime-effective; avoid relying on it for current behavior.

