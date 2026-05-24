# Research: sources/desktop/systemsettings/po/da/systemsettings.po

Source group: `group-017565-2acf0dcf2e22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/da/systemsettings.po`

### Purpose
Danish (`da`) GNU gettext catalog for KDE System Settings / Info Center UI strings. It localizes user-facing text from C++ and QML sources (e.g., `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2024-10-21`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.08.2`
- KDE/i18n markers:
  - `#, kde-format` (KDE formatting expectations)
  - `msgctxt` used for disambiguation and translator context.
- Active translation entries include app titles, descriptions, commands, dialog actions, runner descriptions, and settings labels.
- Obsolete entries are marked with `#~` and are retained for history/reference, not active runtime use.

### Dependencies
- GNU gettext PO tooling and KDE localization pipeline (KI18n extraction/lookup).
- Source-code key stability (`msgid` + optional `msgctxt`) across:
  - C++ files (`app/*.cpp`, `runner/*.cpp`)
  - QML files (`app/qml/*.qml`)
  - UI forms (`.ui`).

### Integration Role
Acts as the Danish locale resource loaded at runtime when user language is Danish. It provides translated labels/messages for navigation, module handling, prompts, and search/runner interactions in System Settings and Info Center.

### Risks / Quality Flags
- Untranslated active strings (`msgstr ""`) remain:
  - `@info:whatsthis` → “Scrollable area”
  - `@option:check ...` → “Show Inapplicable Pages”
- `fuzzy` markers indicate review-needed translations (e.g., `Back`), which may be accepted but are not fully validated.
- `PO-Revision-Date` predates `POT-Creation-Date`, suggesting newly introduced strings may be missing or stale.
- Terminology consistency risk between “Info Center” and “System Settings” branding across strings.

### Study Notes
- Prioritize completion/review of empty and fuzzy active entries.
- Verify contextual correctness of shared UI verbs (`Back`, `Apply Settings`, module/action labels).
- Ignore `#~` entries for runtime behavior; use only for migration/history checks.
- Good candidate for QA pass in Danish locale with both QML and widget views to catch context-sensitive wording.

