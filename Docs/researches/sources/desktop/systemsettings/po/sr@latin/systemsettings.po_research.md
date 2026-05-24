# Research: sources/desktop/systemsettings/po/sr@latin/systemsettings.po

Source group: `group-017637-2306c65c4e34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/sr@latin/systemsettings.po`

**Purpose**
- Serbian Latin (`sr@latin`) localization catalog for KDE `systemsettings`/`Info Center` UI and runner strings.
- Maps source `msgid` strings to localized `msgstr` values, including context-sensitive entries and plural handling.

**Important symbols/configuration**
- PO header metadata defines locale behavior and tooling:
  - `Language: sr@latin`
  - `Plural-Forms: nplurals=4; ...`
  - `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`, `X-Generator: Lokalize 1.5`
- Uses `#, kde-format` and `msgctxt` for KDE formatting/context disambiguation.
- Contains active, `#, fuzzy` (needs review), and `#~` obsolete entries.
- Source references (e.g., `app/main.cpp:61`) tie each string to code locations.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, fuzzy/obsolete semantics).
- KDE i18n extraction/merge pipeline (from `.cpp` and `.qml` sources into POT/PO).
- Runtime depends on matching source strings in System Settings modules and KRunner plugin text.

**Integration role**
- Provides localized text for app chrome, dialogs, CLI option descriptions, and search/runner descriptions.
- Affects user-visible wording in multiple components (`app/*`, `app/qml/*`, `runner/*`) from one catalog.

**Risks**
- Staleness: `POT-Creation-Date: 2026-04-25` vs `PO-Revision-Date: 2017-10-30` suggests many newer strings may be untranslated.
- Quality drift: several empty `msgstr ""` and `fuzzy` entries can cause fallback to English or inaccurate wording.
- Context regressions: wrong/old translations in changed messages (example: fuzzy mapping around “System Information”).
- Locale-specific grammar markers like `|/|` inflection syntax are fragile if edited incorrectly.

**Study notes**
- Prioritize triage of: empty translations, all `fuzzy` entries, and newly added CLI/help strings.
- Validate plural behavior with Serbian Latin rules in real UI paths.
- Review accelerator collisions (`&`) and punctuation consistency after updates.
- Obsolete `#~` block is useful historical context but should not be treated as active coverage.

