# Research: sources/desktop/systemsettings/po/ast/systemsettings.po

Source group: `group-017553-96fccd48413f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ast/systemsettings.po`

### Purpose
Asturian (`Language: ast`) localization catalog for KDE `systemsettings` / Info Center UI strings. It maps source `msgid` text from C++/QML/runner components to translated `msgstr` values.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2024-03-15` (older than POT snapshot)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.02.0`
- Translator identity entries via `msgctxt`:
  - `"NAME OF TRANSLATORS"` / `"EMAIL OF TRANSLATORS"`
- Contextualized strings:
  - Uses `msgctxt` for disambiguation (for example search-empty-state, back button action, whatsthis tooltip).
- Source linkage:
  - `#:` references to concrete sources (`app/main.cpp`, `ModuleView.cpp`, QML pages, runner).
- State markers present:
  - `#, fuzzy` on at least one changed prompt.
  - `#~` obsolete/deprecated entries retained for history.

### Dependencies
- GNU gettext PO tooling conventions.
- KDE i18n pipeline (`kde-format` flags, extraction from C++/QML).
- Runtime locale loading in KDE/Qt localization system.

### Integration role
Provides user-facing Asturian text across:
- App shell labels/titles (`System Settings`, `Info Center`),
- Module lifecycle prompts (`unsaved changes`, apply/reset),
- Navigation/search UI (`Back`, `Show menu`, no-results message),
- KRunner module descriptions.

### Risks
- Incomplete localization: several `msgstr ""` entries still untranslated (falls back to source language at runtime).
- Potential staleness: PO revision predates current POT creation date.
- Fuzzy entry may need reviewer confirmation to avoid semantic drift in critical confirmation dialogs.
- Mixed translated/untranslated metadata/person-role labels can create inconsistent UX.

### Study notes
- Prioritize auditing untranslated and fuzzy strings tied to destructive/apply/discard flows.
- Re-check obsolete (`#~`) messages against current codepath removal to keep catalog clean.
- Validate context-sensitive entries (`msgctxt`) during UI testing to ensure correct meaning in Asturian.

