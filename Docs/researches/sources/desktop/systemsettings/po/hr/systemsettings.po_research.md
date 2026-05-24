# Research: sources/desktop/systemsettings/po/hr/systemsettings.po

Source group: `group-017586-afda3c5a1b76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/hr/systemsettings.po`

### Purpose
Croatian (`hr`) gettext catalog for KDE System Settings / Info Center UI strings. It localizes runtime text from C++/QML sources (`app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`) into Croatian.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2011-07-06` (very old vs POT date)
  - `Language: hr`
  - `Plural-Forms: nplurals=3; ...` (Croatian plural logic)
- Translation units use:
  - `msgid` (source string), `msgstr` (Croatian translation)
  - `msgctxt` for disambiguation
  - `#, kde-format` markers for KDE i18n formatting expectations
- Includes active entries plus obsolete ones (`#~ ...`), and fuzzy markers (`#, fuzzy`) indicating uncertain/outdated translations.

### Dependencies
- GNU gettext PO tooling and KDE localization pipeline.
- Source string extraction from referenced files (e.g., `app/main.cpp`, `app/ModuleView.cpp`, QML files, runner plugin).
- Correct placeholder handling (`%1`) and context preservation (`msgctxt`) by KDE i18n runtime.

### Integration Role
- Loaded at runtime when locale is Croatian.
- Provides user-facing text for:
  - app identity/descriptions (`System Settings`, `Info Center`)
  - actions/dialogs (`Apply Settings`, unsaved-changes prompt)
  - navigation/search states in QML (`Back`, no-results message)
  - KRunner plugin description (`systemsettingsrunner.cpp`)
- Quality of this file directly affects Croatian UX completeness and correctness.

### Risks / Observations
- Significant localization drift risk:
  - Many untranslated `msgstr ""` entries despite modern POT timestamp.
  - `PO-Revision-Date` is from 2011, suggesting the file is stale.
- Fuzzy entries may ship imprecise wording.
- Terminology inconsistency risk (e.g., older KDE-era phrasing vs newer Plasma wording).
- Placeholder/format safety appears mostly intact here, but fuzzy/manual edits always risk `%1` mismatch.

### Study Notes
- Prioritize triage of:
  1. Empty `msgstr` units.
  2. `#, fuzzy` units.
  3. Recently added strings tied to current UI paths (`IntroPage.qml`, sidebar/search, bug-report action).
- Verify style consistency for key product names (`System Settings`, `Info Center`, `Plasma`) and Croatian capitalization conventions.
- Keep obsolete `#~` entries for history only; they do not affect runtime unless reintroduced by merge/update.

