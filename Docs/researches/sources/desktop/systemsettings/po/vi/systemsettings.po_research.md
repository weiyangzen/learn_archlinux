# Research: sources/desktop/systemsettings/po/vi/systemsettings.po

Source group: `group-017649-cc42e50759a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/vi/systemsettings.po`

### Purpose
Vietnamese localization catalog (`vi`) for KDE System Settings / Info Center UI. It maps source `msgid` strings from C++/QML/runner components to Vietnamese `msgstr` output used at runtime.

### Important symbols and configuration
- PO header metadata:
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2023-01-07` (translation likely behind template)
  - `Plural-Forms: nplurals=1; plural=0;` (Vietnamese single plural form)
  - `X-Generator: Lokalize 22.12.0`
- Translator identity contexts:
  - `msgctxt "NAME OF TRANSLATORS"` / `"EMAIL OF TRANSLATORS"`
- Entries span key UI surfaces:
  - App shell (`app/main.cpp`, `SettingsBase.cpp`)
  - Module container and unsaved-changes dialog (`ModuleView.cpp`)
  - QML navigation/search labels (`CategoriesPage.qml`, `SubCategoryPage.qml`)
  - KRunner integration (`runner/systemsettingsrunner.cpp`)
- Markers indicating translation state:
  - `#, fuzzy` on at least one changed warning string
  - Empty `msgstr ""` on some new strings (`Scrollable area`, `Back`, `Show Inapplicable Pages`)

### Dependencies
- GNU gettext PO pipeline (msgid/msgstr/msgctxt semantics).
- KDE i18n extraction/build tooling (`kde-format` comments, source references).
- Upstream source string stability in C++/QML files referenced by `#:` lines.

### Integration role
Acts as the Vietnamese language resource loaded by KDE localization at runtime. It directly affects labels, dialogs, accessibility text, and command/runner descriptions in System Settings and Info Center.

### Risks
- Stale translation revision vs newer POT date can leave new/changed UI strings untranslated.
- `fuzzy` entries risk semantically outdated wording after source text changes.
- Empty translations may surface English fallback in Vietnamese UI, causing mixed-language UX.
- Old obsolete entries (`#~`) add maintenance noise; not runtime-critical but indicate churn/history.

### Study notes
- Prioritize auditing untranslated/fuzzy entries first (high visible impact).
- Check wording consistency for key terms (`module`, `page`, `settings`) across app/QML/runner.
- Confirm tone/terminology for action strings (Apply/Discard/Back) to match KDE Vietnamese conventions.
- Compare with latest POT to quantify drift and estimate localization debt.

