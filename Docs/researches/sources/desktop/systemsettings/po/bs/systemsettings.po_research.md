# Research: sources/desktop/systemsettings/po/bs/systemsettings.po

Source group: `group-017559-281fe3514787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/bs/systemsettings.po`

**Purpose**
- Bosnian (`bs`) localization catalog for KDE System Settings / Info Center UI text.
- Maps English source strings (`msgid`) to Bosnian translations (`msgstr`) for app code and QML surfaces.

**Important Symbols / Configuration**
- PO header metadata defines translation context and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2013-10-18` (very old vs current POT)
  - `Language: bs`
  - `Plural-Forms: nplurals=3; ...` (Bosnian plural rules)
  - KDE-specific markers: `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`, `X-Environment: kde`
- `msgctxt` is used for disambiguation (translator identity fields, UI semantic context, action labels).
- `#, fuzzy` flags indicate uncertain/outdated translations needing review.
- `#~` entries are obsolete/deprecated strings retained for history.

**Dependencies**
- GNU gettext PO workflow (`msgid/msgstr`, plural handling).
- KDE i18n extraction/formatting (`kde-format`, source refs like `app/main.cpp`, `app/qml/*.qml`).
- Upstream source code string IDs must stay stable for translation reuse.

**Integration Role**
- Loaded at runtime via KDE translation infrastructure for Bosnian locale.
- Covers both classic C++ UI strings and QML UI strings, tying translation output directly to end-user labels/messages.
- Supports command-line/help text, module descriptions, dialogs, and runner descriptions.

**Risks / Issues Observed**
- Many untranslated entries (`msgstr ""`) for newer strings (e.g., “Info Center”, “No description available”, several QML labels).
- `PO-Revision-Date` is old, suggesting lag behind current source; likely partial localization quality.
- Fuzzy translations may cause wording drift or semantic mismatch (e.g., “System Information” vs “System Settings” context changes).
- Terminology inconsistency risk across old/new strings due to long maintenance gap.

**Study Notes**
- Prioritize reviewing all empty `msgstr` and `fuzzy` entries first; they are highest user-visible gaps.
- Keep an eye on context-sensitive strings (`msgctxt`) to avoid incorrect literal translation reuse.
- Obsolete `#~` entries are useful for historical phrasing but should not be treated as active coverage.
- Given mixed “System Settings” and “Info Center” branding in current source refs, translator QA should verify product-name consistency across UI.

