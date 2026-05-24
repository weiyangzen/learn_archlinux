# Research: sources/desktop/systemsettings/po/sq/systemsettings.po

Source group: `group-017633-392d18d7b85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/sq/systemsettings.po`

### Purpose
Albanian (`sq`) localization catalog for KDE System Settings / Info Center UI text. It maps English `msgid` strings from C++/QML sources to Albanian `msgstr` values.

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: kdebase-workspace`
  - `POT-Creation-Date: 2026-04-25`
  - Very old translation metadata (`PO-Revision-Date: 2009-07-23`, Launchpad export fields), indicating the file has not been actively maintained despite new template extraction.
- Locale/plural config:
  - `Language: sq`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translator identity placeholders are filled (`NAME OF TRANSLATORS`, `EMAIL OF TRANSLATORS`).
- Many runtime/UI strings are untranslated (`msgstr ""`), including major labels/messages in:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`, QML pages, and runner plugin text.
- Contains `#, fuzzy` entries and obsolete `#~` entries, showing uncertain/legacy mappings (e.g., `System Information` mapped from prior `System Settings` translation context).

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline (`kde-format` markers).
- Source references span C++ and QML files (`app/*.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`), so runtime text coverage depends on current source-template sync.

### Integration role
This file is consumed during KDE localization build/runtime to provide Albanian UI text for System Settings and related runner/help surfaces. Missing translations cause fallback to source language (likely English), reducing localization completeness.

### Risks
- High untranslated ratio leads to mixed-language UI.
- Stale revision metadata vs recent POT date suggests drift from upstream strings.
- `fuzzy` translations may be semantically wrong if accepted without review.
- Obsolete `#~` entries can mislead maintainers if mistaken for active coverage.

### Study notes
- Prioritize translating high-visibility interactive strings first (navigation, apply/discard prompts, search empty state).
- Audit and resolve all `fuzzy` entries explicitly.
- Compare against latest POT to remove obsolete entries and refresh metadata.
- Validate plural behavior with Albanian-specific pluralized messages when present.

