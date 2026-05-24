# Research: sources/desktop/systemsettings/po/ka/systemsettings.po

Source group: `group-017597-dd8c8f8dd71d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ka/systemsettings.po`

**Purpose**
- Georgian (`ka`) localization catalog for KDE `systemsettings`/`Info Center` UI text.
- Maps source `msgid` strings to Georgian `msgstr` values for app UI, QML labels, dialogs, CLI/help text, and runner descriptions.

**Important Symbols / Configuration**
- PO header metadata defines translation context and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.8`
- Uses `msgctxt` for disambiguation (e.g., translator identity fields, search-no-result context, button/action context).
- Contains active entries and obsolete historical entries prefixed with `#~` (kept for reference, not used at runtime).

**Dependencies**
- GNU gettext PO format and KDE localization pipeline (`kde-format` markers).
- Source-code linkage via references like `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.
- Runtime consumers are Qt/KDE i18n calls that resolve these keys by locale.

**Integration Role**
- Provides localized UX copy for:
  - Application identity (`System Settings`, `Info Center`, descriptions, authorship labels).
  - Module workflow prompts (`Apply Settings`, unsaved changes dialog, reset text).
  - Navigation/search UI (`Back`, `Show menu`, no-results text, sidebar labels).
  - KRunner module search description and “System Information” naming.
- Ensures Georgian users see translated strings across both QWidget and QML surfaces.

**Risks**
- Placeholder/format drift risk where `%1` appears; translation must preserve placeholders exactly.
- Source string churn after `POT-Creation-Date` can leave untranslated or outdated entries.
- Obsolete `#~` entries may hide previous terminology decisions and cause inconsistency if reintroduced.
- Plural handling is defined globally; any pluralized re-added strings must align with Georgian grammar rules in this rule set.

**Study Notes**
- No fuzzy markers shown; entries appear finalized, but targeted review should prioritize:
  - `%1`-bearing strings,
  - action verbs tied to settings safety (`Apply`, `Discard`, `Reset`),
  - consistency between “System Settings” vs “Info Center” product naming in Georgian.
- Useful as a representative KDE PO file showing mixed C++/QML string coverage and preserved obsolete history.

