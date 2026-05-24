# Research: sources/desktop/systemsettings/po/he/systemsettings.po

Source group: `group-017583-0706b76df004`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/po/he/systemsettings.po`

**Purpose**
- Hebrew (`Language: he`) localization catalog for KDE System Settings / Info Center UI.
- Maps source `msgid` strings to Hebrew `msgstr` translations for app UI, QML text, actions, prompts, and runner descriptions.

**Important symbols / configuration**
- PO metadata header defines lifecycle and tooling:
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `X-Generator: Lokalize 25.12.1`
- Plural logic is explicitly configured:
  - `Plural-Forms: nplurals=4; ...`
- `#, kde-format` indicates KDE i18n formatting expectations.
- `msgctxt` disambiguates identical strings by context (e.g., translator identity fields, UI meanings).
- Placeholders like `%1` appear in multiple entries and must stay structurally intact.
- Contains active entries plus many obsolete historical entries (`#~ ...`), including some marked `#, fuzzy`.

**Dependencies**
- GNU gettext PO workflow and KDE localization stack (KI18n / KDE format extraction).
- Source strings originate from C++/QML files referenced in comments (e.g., `app/main.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).

**Integration role**
- Runtime language pack input for Hebrew UI in System Settings and related components.
- Bridges desktop shell/module code and user-facing text, including CLI/module listing text and action dialogs.

**Risks / maintenance concerns**
- Placeholder mismatch risk (`%1`, plural forms) can break formatting at runtime.
- Context drift: if upstream `msgid` changes after `POT` updates, translations may become stale or fallback to English.
- Obsolete/fuzzy legacy entries can confuse maintenance if not periodically cleaned.
- RTL language rendering nuances (Hebrew punctuation/order) require UI spot checks beyond string correctness.

**Study notes**
- Prioritize reviewing entries tied to destructive/confirmation actions (apply/discard/reset) for semantic precision.
- Validate plural behavior against Hebrew rules using real count examples.
- Track freshness by comparing `POT-Creation-Date` vs `PO-Revision-Date` during update cycles.

