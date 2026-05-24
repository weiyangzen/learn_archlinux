# Research: sources/desktop/systemsettings/po/pt/systemsettings.po

Source group: `group-017620-250af68a6a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/pt/systemsettings.po`

**Purpose**
- Portuguese (`pt`) localization catalog for KDE `systemsettings`/`Info Center` UI strings.
- Maps English source messages (`msgid`) to Portuguese translations (`msgstr`) used across C++ and QML surfaces.

**Important symbols / configuration**
- PO header metadata defines project and locale behavior:
  - `Project-Id-Version: systemsettings`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-01`
  - `X-Generator: Lokalize 25.12.1`
- Uses `#, kde-format` flags and `msgctxt` for disambiguation (`NAME OF TRANSLATORS`, button/action contexts, search-result context).
- Includes active strings plus obsolete history entries (`#~ ...`) for removed/legacy UI text.

**Dependencies**
- GNU gettext PO tooling and KDE i18n extraction/lookup pipeline.
- Source linkage is explicit via references like:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`

**Integration role**
- Runtime translation layer for system settings modules, startup metadata, actions, warnings, navigation labels, and KRunner integration text.
- Contributes directly to UX consistency across mixed C++/QML UI paths.

**Risks / quality concerns**
- One visible untranslated active entry: `msgid "Back"` has empty `msgstr`, likely causing fallback to English in `SubCategoryPage.qml`.
- `PO-Revision-Date` predates `POT-Creation-Date`, suggesting template may have advanced after last full Portuguese sync.
- Translator metadata appears partially inconsistent (`Your names` has multiple names, `Your emails` lists one).

**Study notes**
- Prioritize filling untranslated active entries and rerun msgfmt/l10n checks.
- Compare with upstream POT to detect newly added/changed strings since 2026-04-25.
- Validate context-sensitive strings (`msgctxt`) to avoid incorrect reuse in Portuguese UI.

