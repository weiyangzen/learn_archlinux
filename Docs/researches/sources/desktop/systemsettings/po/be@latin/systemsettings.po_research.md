# Research: sources/desktop/systemsettings/po/be@latin/systemsettings.po

Source group: `group-017556-1d06cd18c879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/be@latin/systemsettings.po`

### Purpose
Belarusian Latin (`be@latin`) gettext catalog for KDE System Settings / Info Center UI strings. It localizes runtime text from C++/QML/runner components into this locale.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2008-10-06` (very old vs template date)
  - `Language: be@latin`
  - `Plural-Forms: nplurals=4; ...` (critical for correct plural selection)
- Translator identity placeholders are filled (`NAME/EMAIL OF TRANSLATORS`).
- Active entries include:
  - Translated: e.g., `"System Settings" -> "Systemnyja nałady"`, `"Author" -> "Aŭtar"`.
  - Many untranslated `msgstr ""` strings (newer UI text).
  - `#, fuzzy` entries where translation may be outdated or approximate.
- Obsolete strings are retained as `#~` history and are not active at runtime.

### Dependencies
- GNU gettext PO tooling and KDE i18n extraction pipeline.
- Source string references from:
  - C++ (`app/main.cpp`, `ModuleView.cpp`, `SettingsBase.cpp`, etc.)
  - QML (`app/qml/*.qml`)
  - KRunner plugin (`runner/systemsettingsrunner.cpp`)
- Formatting depends on KDE placeholder semantics (`%1`) and context (`msgctxt`).

### Integration role
This file is compiled into locale message catalogs used by System Settings/Info Center when `be@latin` locale is active. It directly affects UI labels, prompts, actions, and module discovery text.

### Risks
- High staleness risk: template is 2026, translation revision is 2008.
- UX inconsistency from many empty translations (fallback to source language likely).
- `fuzzy` entries may show semantically drifted translations.
- Placeholder/context mismatch risk if future edits ignore `%1` or `msgctxt`.
- Potential terminology inconsistency between old preserved translations and newer untranslated UI strings.

### Study notes
- Prioritize review of untranslated and fuzzy entries in:
  - Unsaved-changes dialog/actions (`ModuleView.cpp`)
  - Main app metadata and CLI/help strings (`main.cpp`)
  - Search/empty-state/navigation labels in QML.
- Validate plural behavior with the 4-form rule using representative counts.
- Keep an eye on strings with ellipsis and punctuation conventions (`…` vs `...`) to match KDE style.

