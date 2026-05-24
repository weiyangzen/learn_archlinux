# Research: sources/desktop/systemsettings/po/lt/systemsettings.po

Source group: `group-017602-5940c984453a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/lt/systemsettings.po`

**Purpose**
- Lithuanian (`lt`) gettext PO catalog for KDE System Settings / Info Center UI strings.
- Provides localized text for app UI, CLI options/help, QML labels, dialogs, and runner descriptions.

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-30`
  - `Language: lt`
  - `Plural-Forms: nplurals=4; ...` (Lithuanian plural rules, critical for `%1` count strings).
- Translator identity placeholders are filled (`NAME OF TRANSLATORS`, `EMAIL OF TRANSLATORS`), including one redacted/empty email token (`<>`).
- `#, kde-format` flags indicate KDE/i18n formatting expectations (Qt/KLocalizedString placeholders like `%1`).
- Contains active translations and many obsolete entries prefixed with `#~` (historical strings no longer in template).

**Dependencies**
- Consumed by KDE i18n/gettext tooling and runtime localization stack.
- Source references point to C++/QML call sites (e.g., `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`), so correctness depends on msgid/msgstr alignment with extracted POT.

**Integration Role**
- Acts as the Lithuanian language layer for System Settings and Info Center UX.
- Supports both interactive UI flow (buttons, warnings, navigation) and command-line/help output.
- Maintains consistency across modules, including external app launch messaging and unsaved-changes prompts.

**Risks**
- Placeholder integrity risk: `%1` must be preserved exactly; mistranslation can break runtime substitution.
- Pluralization risk: any mismatch with `nplurals=4` or incorrect indexed `msgstr[n]` in active plural entries would produce grammatically wrong output.
- Metadata drift: `PO-Revision-Date` predates POT creation date, suggesting possible untranslated/new strings in upstream template (cannot confirm from snippet alone).
- Obsolete (`#~`) backlog can increase maintenance noise and hide regression context if not periodically cleaned.

**Study Notes**
- This file is localization data only, not executable logic.
- High-value review points:
  - Verify variable/placeholders (`%1`, newline structure) in critical dialogs.
  - Spot-check security/decision prompts (“Apply/discard changes”) for clarity.
  - Compare against latest POT during sync to detect missing/fuzzy entries.
- Useful for tracing UX text ownership via source-location comments without opening source code immediately.

