# Research: sources/desktop/systemsettings/po/ms/systemsettings.po

Source group: `group-017608-572be076161e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ms/systemsettings.po`

### Purpose
Malay (`ms`) gettext catalog for KDE System Settings / Info Center UI text. It maps English `msgid` strings from source/QML/C++ into Malay `msgstr` values.

### Important symbols / configuration
- Header metadata defines catalog identity and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2011-01-08`
  - `Language: ms`
  - `Plural-Forms: nplurals=2; plural=1;`
- Uses standard gettext markers:
  - `msgctxt` for disambiguation (translator identity, UI context, button/action context).
  - `#, kde-format` flags for KDE formatting handling.
  - `#, fuzzy` indicates potentially outdated/uncertain translations.
  - `#~` marks obsolete/deleted legacy entries kept for reference.
- Source references (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) bind each translatable string to code locations.

### Dependencies
- Depends on KDE i18n/gettext pipeline (string extraction from C++/QML into POT, then PO merge/compile).
- Runtime behavior depends on locale selection and availability of compiled Malay MO/catalog artifacts.
- Indirectly coupled to source string stability in:
  - `app/*.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`

### Integration role
- Provides Malay UI for core shell text (app names, menu labels, buttons, settings actions, search/runner descriptions, dialog prompts).
- Includes both System Settings and Info Center terminology, indicating shared/transitional string surface in one catalog.

### Risks
- Large number of untranslated entries (`msgstr ""`) means English fallback in Malay locale for many visible strings.
- `PO-Revision-Date` (2011) is far older than `POT-Creation-Date` (2026), signaling likely stale localization coverage.
- `fuzzy` entries may be semantically outdated and should not be trusted without review.
- Obsolete (`#~`) history can mislead if translators reuse old wording without checking current UI context.
- Plural configuration may warrant validation against current Malay locale policy in this project/toolchain.

### Study notes
- Prioritize high-visibility untranslated strings first (navigation/actions: “Back”, “Show menu”, “Apply Settings”, search empty-state, module descriptions).
- Review fuzzy entries against current source intent before accepting.
- Compare this file against current POT to measure completion and drift.
- Validate plural rule expectations with KDE/CLDR locale conventions before mass updates.

