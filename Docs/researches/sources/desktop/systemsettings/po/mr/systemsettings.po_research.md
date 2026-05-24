# Research: sources/desktop/systemsettings/po/mr/systemsettings.po

Source group: `group-017607-ca74a1663421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/mr/systemsettings.po`

**Purpose**
- Marathi (`Language: mr`) gettext catalog for KDE System Settings / Info Center UI strings.
- Provides localized text for C++ and QML surfaces (dialogs, buttons, module descriptions, runner text, menu labels).

**Important symbols / configuration**
- Header metadata: `Project-Id-Version`, `POT-Creation-Date: 2026-04-25`, `PO-Revision-Date: 2013-02-23`, translator/team fields.
- Plural rule: `Plural-Forms: nplurals=2; plural=(n!=1);`.
- Context-aware entries use `msgctxt` (e.g., translator identity fields, UI semantic hints like `@action:button`).
- `#, fuzzy` markers indicate uncertain/outdated translations.
- `#~` prefixed blocks are obsolete entries retained for history, not active runtime strings.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr` mapping).
- KDE i18n pipeline (KI18n/Lokalize), with source references to:
  - C++ (`app/main.cpp`, `app/ModuleView.cpp`, `runner/systemsettingsrunner.cpp`, etc.)
  - QML/UI (`app/qml/*.qml`, `app/externalModule.ui`).

**Integration role**
- Loaded at runtime when Marathi locale is active, substituting English source strings in System Settings and related launcher/runner surfaces.
- Helps keep CLI/module discovery text and GUI labels consistent across app and runner contexts.

**Risks / gaps**
- Many untranslated entries (`msgstr ""`) remain, so Marathi users will see fallback English in multiple places.
- Very old `PO-Revision-Date` vs recent POT date suggests likely drift from current source text.
- Fuzzy translations may be semantically stale (e.g., wording changes like “System Information” vs “System Settings”).
- Mixed legacy/modern terminology may reduce UI consistency.

**Study notes**
- Prioritize auditing untranslated + fuzzy entries first; they are highest user-visible quality gaps.
- Treat `#~` entries as historical reference only during migration/cleanup.
- Cross-check changed source strings around `Info Center` / `System Information` naming to avoid terminology regression in Marathi.

