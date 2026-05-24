# Research: sources/desktop/systemsettings/po/az/systemsettings.po

Source group: `group-017554-a040b84533a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/az/systemsettings.po`

### Purpose
Azerbaijani (`az`) localization catalog for KDE `systemsettings`/Info Center UI text. It maps source English `msgid` strings to Azerbaijani `msgstr` translations used across app UI, QML, and runner surfaces.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-03-04`
  - `Language: az`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.2`
- Context and formatting controls:
  - `msgctxt` used for disambiguation (e.g., translator metadata, button/action meanings).
  - `#, kde-format` marks KDE/i18n formatting semantics.
  - Placeholders/tokens to preserve exactly: `%1`, `:q:`, newline-separated prompts.
- Obsolete entries are retained with `#~` (historical strings no longer active in current POT).

### Dependencies
- GNU gettext PO workflow (extraction/merge/compile pipeline).
- KDE i18n stack (`kde-format`, KI18n, runtime string lookup).
- Source linkage to C++/QML locations (`app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`) via references for translator context.

### Integration role
This file is the Azerbaijani language layer for System Settings and related components:
- Core app labels/messages (navigation, apply/discard prompts, descriptions).
- QML-facing text (`IntroPage`, categories/search empty states, menu/back actions).
- Runner text (`systemsettingsrunner`) for search/integration with launcher workflows.

### Risks
- Placeholder integrity risk: mistranslating or altering `%1`/`:q:` can break runtime substitutions.
- Context sensitivity risk: same English term may require different Azerbaijani wording; incorrect `msgctxt` handling can produce awkward UI.
- Minor quality issues visible in current content (example: `"C ari səhifədə..."` spacing artifact), suggesting possible proofreading gaps.
- Staleness risk: `PO-Revision-Date` predates `POT-Creation-Date`, so newest source strings may be untranslated/fuzzy elsewhere.
- Obsolete (`#~`) entries can confuse manual reviews if mistaken as active strings.

### Study notes
- Prioritize QA on:
  - substitution tokens and punctuation,
  - multiline confirmation dialogs,
  - terminology consistency (`System Settings`, `Info Center`, action verbs).
- Cross-check translations in high-visibility flows:
  - unsaved changes prompt,
  - module launch/relaunch strings,
  - runner search description.
- Review and clean suspicious text artifacts before release (spacing/grammar/terminology consistency).

