# Research: sources/desktop/systemsettings/po/ga/systemsettings.po

Source group: `group-017580-c7f8573446ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ga/systemsettings.po`

**Purpose**
- Irish (`ga`) localization catalog for KDE System Settings / Info Center UI and runner text.
- Maps source `msgid` strings from C++/QML/UI files to Irish `msgstr` translations for runtime i18n display.

**Important Symbols / Configuration**
- PO header metadata is present and current-looking:
  - `Project-Id-Version: kdebase/systemsettings.po`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-18`
  - `Language: ga`
- Pluralization rule is explicitly configured: `nplurals=5` with Irish-specific expression.
- Translator identity contexts are filled:
  - `msgctxt "NAME OF TRANSLATORS"` / `EMAIL OF TRANSLATORS`.
- Source-location comments (`#: app/...`) link entries to implementation points (e.g., `app/main.cpp`, `app/ModuleView.cpp`, `runner/systemsettingsrunner.cpp`, QML files).

**Dependencies**
- Consumed by KDE’s gettext-based localization pipeline (`kde-format` annotated entries).
- Indirectly depends on string extraction from referenced C++/QML/UI sources (`main.cpp`, `SettingsBase.cpp`, `ModuleView.cpp`, `*.qml`, runner code).
- Runtime dependency is the System Settings/Info Center app loading the `ga` catalog.

**Integration Role**
- Provides user-facing Irish text for:
  - App identity/branding (“System Settings”, “Info Center”).
  - Module/CLI messaging (“List all possible modules”, “Configuration module to open”).
  - Interaction prompts (unsaved changes, apply/reset, navigation actions).
  - KRunner integration description for systemsettings runner.
- Ensures consistency across mixed UI layers (Qt Widgets UI file + QML + backend strings).

**Risks / Gaps**
- Several entries are still untranslated (`msgstr ""`), including important UX strings like:
  - “Centralized and convenient overview of system information.”
  - Unsaved-changes confirmation text.
  - “Show menu”, “Show Inapplicable Pages”, bug-report action, runner description.
- Missing translations can cause fallback-to-English fragments, reducing language consistency.
- PO revision date predates POT creation date, suggesting catalog may lag template updates and need sync/review.

**Study Notes**
- Prioritize auditing empty `msgstr` entries first; they are highest-impact localization debt.
- Verify terminology consistency for key product nouns already translated (e.g., “Socruithe an Chórais”, “Lárionad Eolais”).
- Re-run merge/update workflow (`msgmerge`-style in KDE localization process) to align with newest POT before final translation pass.

