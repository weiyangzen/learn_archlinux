# Research: sources/desktop/systemsettings/po/ro/systemsettings.po

Source group: `group-017624-27391b4a0697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ro/systemsettings.po`

**Purpose**
- Romanian (`ro`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps English source strings (`msgid`) to Romanian translations (`msgstr`) used at runtime.

**Important Symbols / Configuration**
- PO header metadata defines translation context and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: ro`
  - `Plural-Forms: nplurals=3; ...` (Romanian plural logic)
  - `X-Generator: Lokalize 25.08.1`
- `msgctxt` is used for disambiguation (for example translator identity fields and UI-context-specific strings).
- `#, kde-format` marks KDE-format-aware messages (placeholder/format handling).
- `#:` source references tie entries to code/QML/UI files (e.g., `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/...`, `runner/systemsettingsrunner.cpp`).
- `#~` entries are obsolete/removed historical translations kept for reference; some are marked `fuzzy`.

**Dependencies**
- Depends on KDE i18n/gettext PO workflow and extraction from source files.
- Coupled to string keys in C++/QML/UI sources referenced by `#:` comments.
- Uses localization tooling conventions from KDE/Lokalize.

**Integration Role**
- Provides user-facing Romanian text for app titles, actions, prompts, search/runner descriptions, and settings-page labels.
- Supports both “System Settings” and “Info Center” branding strings in the same catalog.
- Ensures runtime internationalization consistency across C++ widgets and QML views.

**Risks**
- Header date mismatch (`POT` newer than `PO`) can indicate untranslated/new upstream strings may exist.
- Placeholder-sensitive strings (e.g., `%1`, `:q:`) risk runtime issues if altered incorrectly.
- Obsolete/fuzzy legacy entries can cause maintenance noise and reviewer confusion if not periodically cleaned.
- Terminology drift risk across related strings (e.g., “System Settings”, “Configurări de sistem”, “Centru de informații”).

**Study Notes**
- Verify placeholder fidelity (`%1`, plural forms, punctuation/newlines) against source.
- Compare this PO against latest POT to identify missing or outdated entries.
- Review consistency of key UX terms across active entries, especially navigation/actions.
- Treat `#~` block as historical context only; it is useful for migration/history but not active runtime output.

