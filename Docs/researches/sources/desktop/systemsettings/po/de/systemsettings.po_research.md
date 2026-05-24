# Research: sources/desktop/systemsettings/po/de/systemsettings.po

Source group: `group-017566-09aeb8f04886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/de/systemsettings.po`

### Purpose
German (`de`) gettext translation catalog for KDE System Settings / Info Center UI strings. It localizes runtime text from C++ and QML sources into German for end-user display.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-22`
  - `Language: de`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.2`
- Core gettext fields in use:
  - `msgid` source string, `msgstr` German translation
  - `msgctxt` disambiguation context (for translator/runtime clarity)
  - `#: file:line` source references for maintainability
- Contains active strings and many obsolete entries marked `#~` (kept history, not used at runtime).

### Dependencies
- Gettext/Qt i18n pipeline (`kde-format` markers).
- Source strings from:
  - `app/*.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- Translation tooling/workflow (e.g., Lokalize) and KDE l10n infrastructure.

### Integration Role
- Loaded by KDE localization at runtime when locale is German.
- Provides translated UI labels, actions, prompts, and descriptions for:
  - App identity (“System Settings”, “Info Center”)
  - Navigation/actions (“Back”, “Show menu”, “Apply Settings”)
  - State and confirmation dialogs (unsaved changes flow)
  - Runner/search descriptions.

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`, so newest template strings may be untranslated or outdated.
- Semantic risk in UX-critical prompts (apply/discard wording) if translation drift occurs.
- Obsolete (`#~`) entries can create maintenance noise and make review harder.
- Inconsistent style/capitalization across long-lived translations can reduce UI consistency.

### Study Notes
- Verify untranslated/fuzzy status against current POT, especially post-`2026-04-25` updates.
- Focus QA on high-impact interaction strings:
  - unsaved-changes dialog
  - module launch/relaunch messaging
  - search/no-results and navigation labels.
- Review plural handling correctness (`n != 1`) for all pluralized entries still active.


