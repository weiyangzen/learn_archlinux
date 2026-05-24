# Research: sources/desktop/systemsettings/po/et/systemsettings.po

Source group: `group-017573-b43224ae8465`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/et/systemsettings.po`

**Purpose**
- Estonian (`et`) gettext catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` values from C++/QML code to localized `msgstr` text shown at runtime.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2022-11-17` (translation appears older than template)
  - `Language: et`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Context features:
  - `msgctxt` used to disambiguate UI meaning (e.g., button/action contexts).
  - Source references (`#: app/...`) tie strings back to implementation files.
- Translation state markers:
  - `#, fuzzy` entries need review.
  - Some `msgstr ""` are untranslated.
  - `#~` entries are obsolete/removed historical strings kept for reference.

**Dependencies**
- Gettext/KDE i18n pipeline (`kde-format`, PO tooling such as Lokalize).
- Runtime consumers in:
  - `app/*.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- Depends on source-string stability: msgid changes in code invalidate existing translations.

**Integration role**
- Locale resource for `et` language pack in System Settings.
- Provides localized labels, dialogs, actions, search/runner descriptions, and command-line/help text.
- Includes both “System Settings” and “Info Center” branding strings, indicating shared catalog usage paths.

**Risks**
- Staleness risk: PO revision date predates POT date by years; likely incomplete against current source.
- Quality risk from `fuzzy` entries (possibly outdated wording).
- UX gaps from untranslated strings (empty `msgstr`, e.g., “Scrollable area”, “Show Inapplicable Pages”, bug-report action, runner description).
- Terminology drift possible where old/obsolete entries suggest substantial UI evolution.

**Study notes**
- Prioritize translation QA on active non-obsolete entries with `fuzzy` or empty `msgstr`.
- Re-run merge/update workflow (`msgmerge`/Lokalize sync) against latest POT to surface missing keys cleanly.
- Validate contextual translations (`msgctxt`) in UI, especially short action labels like “Back” and settings toggles.
- Keep plural handling tests for Estonian forms on any `%1` count-based strings.

