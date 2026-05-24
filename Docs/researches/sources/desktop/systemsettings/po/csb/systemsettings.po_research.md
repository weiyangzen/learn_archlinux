# Research: sources/desktop/systemsettings/po/csb/systemsettings.po

Source group: `group-017564-346f231c0d6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/csb/systemsettings.po`

**Purpose**
- Kashubian (`csb`) localization catalog for KDE System Settings / Info Center UI text.
- Maps English `msgid` strings from C++/QML sources to Kashubian `msgstr` translations.

**Important symbols / configuration**
- PO header metadata defines catalog behavior:
  - `Language: csb`
  - `Plural-Forms: nplurals=3; ...` (critical for correct plural selection)
  - `POT-Creation-Date: 2026-04-25` vs `PO-Revision-Date: 2009-12-12`
- `#, kde-format` marks KDE-formatted strings (placeholders like `%1` must be preserved).
- `msgctxt` disambiguates identical source text in different contexts.
- Source references like `#: app/main.cpp:61` link each entry to originating code location.
- `#, fuzzy` flags indicate potentially outdated/uncertain translations.
- `#~` obsolete entries retain removed historical strings for translator reference.

**Dependencies**
- GNU gettext PO tooling (`msgmerge`, `msgfmt`) and KDE i18n pipeline (KI18n/Lokalize workflows).
- Upstream source string extraction from `app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`.
- Runtime consumers are KDE System Settings and related launcher/runner components.

**Integration role**
- Provides localized labels, descriptions, prompts, CLI option help, and navigation text across:
  - main app branding (“System Settings”, “Info Center”)
  - module view actions and unsaved-change dialogs
  - QML navigation/search UI
  - KRunner plugin descriptions
- Missing translations fall back to English, so catalog completeness directly affects UX quality.

**Risks**
- Large freshness gap: template is from 2026 while translation revision is from 2009.
- Multiple empty `msgstr` entries mean visible English fallback in Kashubian locale.
- `fuzzy` entries may contain semantically stale wording after source-text changes.
- Branding drift risk (“Info Center” vs “System Settings” wording changes) can create inconsistency.

**Study notes**
- Prioritize non-obsolete, currently referenced entries with empty/fuzzy translations.
- Validate placeholder integrity (`%1`) and context-specific wording before clearing `fuzzy`.
- Re-run merge/validation tooling after updates to catch plural/context issues.
- Obsolete (`#~`) strings are historical; do not treat them as active UI coverage.

