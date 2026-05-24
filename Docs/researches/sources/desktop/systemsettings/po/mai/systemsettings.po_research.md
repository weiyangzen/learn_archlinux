# Research: sources/desktop/systemsettings/po/mai/systemsettings.po

Source group: `group-017604-7ac5a883e147`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/mai/systemsettings.po`

### Purpose
Maithili (`mai`) localization catalog for KDE System Settings / Info Center UI text. It maps source `msgid` strings from C++/QML/runner components to translated `msgstr` values used at runtime by KDE i18n.

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `Language: mai`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2026-04-25`
  - Very old `PO-Revision-Date: 2010-01-29` (translation age signal).
- Context-sensitive keys:
  - `msgctxt` used for disambiguation (`NAME OF TRANSLATORS`, button/action contexts, etc.).
- Format handling:
  - `#, kde-format` indicates KDE formatting/i18n pipeline expectations.
  - Placeholders like `%1` must be preserved in translations.
- State markers:
  - `#, fuzzy` entries indicate uncertain/outdated translations.
  - `#~` entries are obsolete/deprecated strings retained for history.

### Dependencies
- KDE translation toolchain (Gettext PO format + KDE i18n extraction/merge).
- Source strings originate from:
  - `app/*.cpp` (main app/module UI strings),
  - `app/qml/*.qml` (QML UI text),
  - `runner/systemsettingsrunner.cpp` (KRunner integration text).
- Build/release localization flow depends on matching current POT template.

### Integration role
This file is the Maithili language layer for System Settings UX. When locale is `mai`, KDE loads these mappings so labels, prompts, and actions appear localized. Coverage affects both classic app views and QML pages.

### Risks / quality concerns
- Large untranslated surface: many `msgstr ""` entries, so users will see fallback English for key UI text.
- Staleness risk: revision date (2010) vs POT date (2026) suggests many newer strings are unreviewed.
- `fuzzy` entries may be semantically incorrect if accepted without review.
- Placeholder safety risk if future translations alter `%1` tokens.
- Inconsistent terminology likely due to mixed old/new translations and untranslated entries.

### Study notes
- Prioritize translating high-visibility runtime strings (unsaved changes dialog, navigation/buttons, module descriptions).
- Resolve all `fuzzy` entries with source-context verification.
- Audit `%1` and any future pluralized strings against `Plural-Forms`.
- Review obsolete `#~` entries only as terminology reference; they are not active.
- Given age gap, this file likely needs a full refresh against the current POT, not just incremental edits.

