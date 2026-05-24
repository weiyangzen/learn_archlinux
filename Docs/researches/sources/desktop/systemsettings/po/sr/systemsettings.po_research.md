# Research: sources/desktop/systemsettings/po/sr/systemsettings.po

Source group: `group-017634-0927ec8c7eb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/sr/systemsettings.po`

### Purpose
Serbian (`sr`) gettext PO catalog for KDE System Settings / Info Center UI strings. It localizes user-facing text from C++/QML/runner components into Serbian Cyrillic.

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25` vs `PO-Revision-Date: 2017-10-30` (translation is much older than template).
  - `Language: sr`
  - `Plural-Forms: nplurals=4; ...` (Serbian plural logic is explicitly configured).
- Translation structure:
  - `msgid` source text, `msgstr` Serbian translation.
  - `msgctxt` disambiguation (e.g., button meaning of “Back”, search-no-results context).
  - Source references like `app/main.cpp:61`, `app/qml/...` tie entries to code locations.
- Flags / state markers:
  - `#, fuzzy` indicates potentially outdated/uncertain translations.
  - `#~` marks obsolete/removed strings retained for history.
- KDE-specific string morphology appears in some entries (`|/|`, `$[...]`) for grammatical inflection handling.

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline (Lokalize metadata present).
- Runtime string extraction in:
  - C++ (`app/*.cpp`, `runner/systemsettingsrunner.cpp`)
  - QML (`app/qml/*.qml`)
  - UI forms (`app/externalModule.ui`)
- Placeholder compatibility with source format (`%1` substitutions).

### Integration Role
This file is the Serbian locale layer consumed at build/runtime to render translated UI text in System Settings and related runner/Info Center surfaces. It bridges extracted source strings to end-user localized output.

### Risks
- **Staleness risk:** PO last revised in 2017 while POT is 2026; many new strings are untranslated (`msgstr ""`).
- **Quality risk:** `fuzzy` entries may be semantically drifted from updated English source.
- **Consistency risk:** Mixed translation completeness across renamed features (“System Information”, “Info Center”).
- **Formatting risk:** `%1` placeholders and KDE grammar macros must remain structurally valid to avoid runtime rendering issues.

### Study Notes
- Prioritize audit of empty `msgstr` and `fuzzy` entries first; they are likely current UX gaps.
- Compare against current POT to quantify untranslated/new/obsolete counts.
- Validate terminology consistency for “System Settings” vs “Info Center” across runner and main app strings.
- Keep plural-form behavior in mind when touching pluralized Serbian entries.

