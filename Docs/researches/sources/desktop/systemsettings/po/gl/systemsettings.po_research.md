# Research: sources/desktop/systemsettings/po/gl/systemsettings.po

Source group: `group-017581-2cdf5a132d92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/gl/systemsettings.po`

**Purpose**
- Galician (`gl`) localization catalog for KDE System Settings / Info Center UI and runner strings.
- Maps English `msgid` keys from C++/QML/UI sources to Galician `msgstr` text.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2025-05-16`
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Context-aware entries use `msgctxt` (important for disambiguation, e.g., button “Back”).
- Contains active translations, fuzzy markers (`#, fuzzy`), and obsolete history entries (`#~ ...`).
- Source references (`#: app/...`) identify where each string is used.

**Dependencies**
- GNU gettext PO tooling and KDE i18n pipeline (`kde-format`, Lokalize metadata).
- Upstream template (`.pot`) generated from:
  - C++ files (`app/main.cpp`, `SettingsBase.cpp`, `ModuleView.cpp`, etc.)
  - QML (`app/qml/*.qml`)
  - UI forms (`externalModule.ui`)
  - KRunner plugin (`runner/systemsettingsrunner.cpp`)

**Integration role**
- Loaded at runtime by KDE translation infrastructure to localize System Settings and related components in Galician.
- Supports both desktop UI and command/runner descriptions.
- Obsolete entries preserve historical translations but are ignored by runtime.

**Risks / quality signals**
- One visible untranslated string: `Show Inapplicable Pages` has empty `msgstr`.
- Fuzzy entries may indicate pending review and potential wording mismatches.
- Header dates show template newer than translation revision; likely drift with newly added/changed strings.
- Translator identity placeholders (`NAME/EMAIL OF TRANSLATORS`) still map to older contributor data; not runtime-critical but maintenance signal.

**Study notes**
- Prioritize auditing `fuzzy` and empty `msgstr` entries first; they are highest localization risk.
- Compare against latest POT to quantify translation completeness and staleness.
- Keep an eye on context-heavy UI actions (`@action:button`, `@option:check`) where mistranslation can alter UX meaning.

