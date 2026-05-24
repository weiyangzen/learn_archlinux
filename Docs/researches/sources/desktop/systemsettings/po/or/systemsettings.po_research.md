# Research: sources/desktop/systemsettings/po/or/systemsettings.po

Source group: `group-017617-d610460d2064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/or/systemsettings.po`

**Purpose**
- Oriya (`or`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps English `msgid` strings from C++/QML sources to translated `msgstr` values.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `Language: or`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2009-01-02` (very old compared to template date)
- `#, kde-format` flags indicate KDE i18n formatting expectations.
- `msgctxt` entries disambiguate context (translator identity placeholders, UI action context, etc.).
- Source references (`app/main.cpp`, `ModuleView.cpp`, QML files, runner) show where strings are used.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, header semantics).
- KDE localization pipeline (`ki18n`, `kde-format`, context-aware extraction from C++/QML).

**Integration role**
- Loaded at runtime to present System Settings UI text in Oriya.
- Covers app identity, module navigation/actions, CLI options/help, unsaved-change prompts, sidebar labels, and runner descriptions.

**Risks**
- Most `msgstr` values are empty: likely falls back to English for many/most strings.
- Staleness risk: PO revision is from 2009 while POT is from 2026, so new/changed strings may be untranslated or outdated.
- Placeholder translator fields (`"Your names"`, `"Your emails"`) remain untranslated, indicating incomplete localization maintenance.

**Study notes**
- High-priority review targets: user-facing critical prompts (`Apply Settings`, unsaved changes dialog), navigation labels (`Back`, `Show menu`), and search/no-result messaging.
- Verify formatting/placeholders in strings with `%1` and multiline prompts to avoid runtime rendering issues.
- Compare against current POT to identify missing/obsolete entries and translation coverage gaps.

