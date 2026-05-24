# Research: sources/desktop/systemsettings/po/th/systemsettings.po

Source group: `group-017643-48d4bff0da3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/th/systemsettings.po`

**Purpose**
- Thai (`th`) GNU gettext PO catalog for KDE `systemsettings`/`Info Center` UI strings.
- Localizes app text from C++/QML sources (menus, dialogs, buttons, CLI help, runner descriptions, metadata).

**Important symbols/configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2025-03-03`
  - `Language: th`, UTF-8
  - `Plural-Forms: nplurals=1; plural=0;` (Thai single plural form handling)
- Uses `msgctxt` for disambiguation (translator identity fields, UI semantic context like button/action meaning).
- Preserves format placeholders like `%1` and markup-sensitive strings.
- Contains active entries plus many obsolete (`#~`) historical strings; some marked `#, fuzzy`.

**Dependencies**
- KDE i18n/l10n pipeline (gettext PO tooling + KDE `kde-format` conventions).
- Source string keys linked to code locations such as:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`
  - QML files under `app/qml/`
  - `runner/systemsettingsrunner.cpp`
- Runtime depends on locale loading infrastructure to pick Thai catalog.

**Integration role**
- Provides Thai UI text at runtime for System Settings and Info Center flows.
- Supports both desktop UI and command-line/help text exposed by the app.
- Ensures search/runner descriptions and module-management prompts are localized.

**Risks / quality concerns**
- Template drift risk: `POT-Creation-Date` (2026) is newer than `PO-Revision-Date` (2025), suggesting untranslated/new strings may exist.
- Confirmed untranslated active entries with empty `msgstr`:
  - `Scrollable area`
  - `Back`
  - `Show Inapplicable Pages`
- `fuzzy`/obsolete entries indicate prior uncertainty or legacy wording; not runtime-active but signal maintenance debt.
- Placeholder/context accuracy is critical (`%1`, action labels); mistranslation can break clarity or formatting.

**Study notes**
- Prioritize filling empty active `msgstr` values first (user-visible gaps).
- Re-run msgmerge/update against latest POT and review context-bearing entries (`msgctxt`) carefully.
- Validate Thai phrasing consistency for key app terms (`System Settings`, `Info Center`, action verbs like Apply/Reset/Back).


