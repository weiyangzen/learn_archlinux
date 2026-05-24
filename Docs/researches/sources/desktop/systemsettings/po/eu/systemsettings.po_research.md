# Research: sources/desktop/systemsettings/po/eu/systemsettings.po

Source group: `group-017574-4301c4066fd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/systemsettings/po/eu/systemsettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/systemsettings/po/eu/systemsettings.po)

**Purpose**
- Basque (`eu`) localization catalog for KDE `systemsettings`/`Info Center` UI strings.
- Maps English source messages (`msgid`) to Basque translations (`msgstr`) for C++ and QML surfaces.

**Important symbols/configuration**
- PO header metadata defines catalog identity and workflow:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-02-10`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.2`
- `#, kde-format` marks entries formatted via KDE i18n tooling.
- `msgctxt` disambiguates strings (e.g., translator identity, button meaning, search-no-results context).
- Positional placeholders and tokens must be preserved in translation:
  - `%1` (runtime substitution)
  - `:q:` (runner query token)
  - embedded newlines in multi-line prompts.
- `#~` entries are obsolete/removed historical translations retained for translator reference.

**Dependencies**
- GNU gettext PO format and KDE localization pipeline.
- Source-string extraction from referenced files such as:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`
  - QML files under `app/qml/`
  - `runner/systemsettingsrunner.cpp`
- Runtime selection depends on system locale being Basque.

**Integration role**
- Provides end-user Basque text in System Settings and related runner/search surfaces.
- Supports both app-level labels and action/help text, including warnings, dialogs, and navigation controls.

**Risks**
- Placeholder/token drift (`%1`, `:q:`, newline structure) can break runtime formatting or search semantics.
- If source strings change after `POT-Creation-Date` without PO update, users may see fallback English.
- Obsolete (`#~`) and prior fuzzy-marked history can confuse maintenance if accidentally reintroduced.
- Inconsistent terminology across active strings can reduce UX coherence.

**Study notes**
- Translator attribution shows long-term maintenance continuity, useful for tracing terminology decisions.
- Presence of many obsolete entries indicates significant historical UI evolution; active vs obsolete separation should be respected during audits.
- Good candidate file for i18n QA checks: placeholder validation, plural handling, and untranslated-string scan.

