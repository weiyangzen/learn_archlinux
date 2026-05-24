# Research: sources/desktop/systemsettings/po/pl/systemsettings.po

Source group: `group-017619-1b70d4f6fde8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/pl/systemsettings.po`

### Purpose
Polish (`pl`) gettext catalog for KDE System Settings / Info Center UI. It maps English source strings (`msgid`) to Polish translations (`msgstr`) for app text, QML labels, actions, CLI/help text, and KRunner plugin descriptions.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-05-09`
  - `Language: pl`
  - `X-Generator: Lokalize 26.04.0`
- Plural rules:
  - `Plural-Forms: nplurals=3; ...` (Polish 3-form plural logic)
- Contextual translation keys:
  - `msgctxt` used for disambiguation (e.g., translator metadata, UI semantics like button/back action).
- Source linkage:
  - `#:` references tie entries to C++/QML locations (e.g., `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).
- Obsolete history:
  - Many `#~` entries preserve removed/old strings for translator history.

### Dependencies
- GNU gettext PO workflow (`msgid/msgstr/msgctxt`, plural handling).
- KDE localization toolchain (ECM/KI18n + Lokalize/editor workflow).
- Runtime string consumers in System Settings frontend (C++ + QML) and runner plugin.

### Integration role
This file is the Polish localization layer for user-visible text across:
- Application identity and descriptions (“System Settings”, “Info Center”).
- Navigation/actions (“Back”, “Show menu”, apply/discard changes prompts).
- Settings UI options and help text.
- Runner discovery text for searching settings modules.

### Risks
- Translation drift when source strings change (especially with frequent UI evolution).
- Context-sensitive wording quality issues if `msgctxt` is ignored/misread.
- Pluralization correctness depends on exact placeholder usage in code.
- Obsolete (`#~`) entries can hide legacy terminology and create inconsistency if revived manually.

### Study notes
- Good file to trace UX copy surface area because it references many core entry points (`main.cpp`, `SettingsBase.cpp`, QML pages, runner).
- Review likely high-impact strings first: unsaved-changes dialog, settings actions, and discovery/search labels.
- Obsolete block indicates historical feature/UI shifts (icon/tree/sidebar modes), useful for understanding past architecture and naming.

