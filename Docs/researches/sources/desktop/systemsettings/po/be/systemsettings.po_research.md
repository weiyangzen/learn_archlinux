# Research: sources/desktop/systemsettings/po/be/systemsettings.po

Source group: `group-017555-e72559bba08e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/be/systemsettings.po`

### Purpose
Belarusian (`be`) localization catalog for KDE System Settings / Info Center UI text.  
It maps source `msgid` strings from C++/QML/UI files to Belarusian `msgstr` translations used at runtime.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version`, `POT-Creation-Date: 2026-04-25`, `PO-Revision-Date: 2026-03-31`
  - `Language: be`, translator/team info, Crowdin tracking fields.
- Plural rules:
  - `Plural-Forms: nplurals=4; ...`
  - Critical for Belarusian plural inflection correctness in `%1 item(s)`-style strings.
- Contextual translation keys:
  - `msgctxt` used for disambiguation (e.g., translator identity fields, search-result context, button semantics).
- Format marker:
  - `#, kde-format` indicates KDE i18n formatting expectations (placeholders like `%1` must be preserved).
- Obsolete history:
  - Many `#~` entries are deprecated/removed source strings kept for translation history.
  - Some obsolete entries are marked `#, fuzzy`, indicating uncertain legacy mappings.

### Dependencies
- KDE/Qt i18n stack (GNU gettext-style PO handling via KDE frameworks).
- Source references embedded in comments, e.g.:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.
- Upstream template (`.pot`) and translation sync workflow (Crowdin metadata suggests hosted localization pipeline).

### Integration role
- Loaded by localization infrastructure when UI locale is Belarusian.
- Supplies visible strings for:
  - App identity and descriptions (“System Settings”, “Info Center”),
  - Navigation/actions (“Back”, “Show menu”, “Apply Settings”),
  - Warnings/prompts (unsaved changes),
  - Runner/search descriptions.
- Directly affects usability and polish of Belarusian UI experience.

### Risks
- Placeholder integrity risk: `%1` must remain intact and ordered correctly.
- Context drift risk: if source semantics change but `msgid` stays similar, old translation may become subtly wrong.
- Obsolete/fuzzy clutter can confuse maintenance if not periodically cleaned.
- Pluralization correctness is high-impact; wrong `msgstr[n]` causes grammatically broken output.

### Study notes
- Review active (non-`#~`) entries first; treat `#~` as archival.
- Cross-check high-impact interactive strings (warnings/buttons) for tone and clarity.
- Validate plural-bearing entries against Belarusian grammar and runtime substitution.
- When researching behavior, use the referenced source paths to locate exact UI usage context.

