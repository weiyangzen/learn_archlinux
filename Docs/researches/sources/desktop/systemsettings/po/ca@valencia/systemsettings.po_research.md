# Research: sources/desktop/systemsettings/po/ca@valencia/systemsettings.po

Source group: `group-017562-d1850eed3845`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ca@valencia/systemsettings.po`

### Purpose
Catalan (Valencian) localization catalog for KDE `systemsettings`/`Info Center` UI text. It maps English source strings (`msgid`) to `ca@valencia` translations (`msgstr`) used at runtime by KDE i18n.

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `Language: ca@valencia`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `X-Generator: Lokalize 25.04.0`
- Translator identity placeholders resolved via:
  - `msgctxt "NAME OF TRANSLATORS"`
  - `msgctxt "EMAIL OF TRANSLATORS"`
- Context-sensitive entries use `msgctxt` (important for disambiguation), e.g.:
  - search no-results message
  - back button action context
  - KCM page visibility option context
- Source references (`#: app/...`, `runner/...`, `qml/...`) tie strings to C++/QML call sites.

### Dependencies
- KDE/Qt localization stack (GNU gettext-style PO workflow via KDE i18n tooling).
- Upstream POT template generated from C++/QML (`kde-format` markers indicate KDE extraction/format expectations).
- Runtime consumers include:
  - `app/main.cpp`, `ModuleView.cpp`, `SettingsBase.cpp`, `SidebarMode.cpp`
  - QML views (`CategoriesPage.qml`, `IntroPage.qml`, etc.)
  - KRunner plugin (`runner/systemsettingsrunner.cpp`)

### Integration Role
- Provides user-visible text for System Settings and Info Center flows:
  - app identity/description, module launching, navigation labels, dialogs, unsaved-changes prompts, bug-report action, sidebar labels, runner descriptions.
- Ensures Valencian locale consistency across both classic QWidget and QML surfaces plus KRunner integration.

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`, so template may contain newer/changed strings not yet reflected here.
- Any source-string changes in code can invalidate existing translations (fallback to English if untranslated/fuzzy).
- Context mistakes (`msgctxt`) can cause incorrect translation reuse.
- UI constraints (button widths, ellipsis usage like `…`) may cause truncation/layout issues in some views.

### Study Notes
- This file is data-only (no logic), but it is critical for UX quality and discoverability.
- High-value verification points:
  - unsaved-changes dialog wording accuracy
  - runner search description clarity
  - terminology consistency for “System Settings”, “Info Center”, and module-related terms.
- For future diffs, prioritize checking newly added `msgid`s after POT bumps and any fuzzy/untranslated entries.

