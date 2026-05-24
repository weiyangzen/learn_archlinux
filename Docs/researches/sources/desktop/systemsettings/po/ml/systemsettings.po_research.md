# Research: sources/desktop/systemsettings/po/ml/systemsettings.po

Source group: `group-017606-c5d78b01ab46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/ml/systemsettings.po`

- **Purpose**
  - Malayalam (`ml`) GNU gettext PO catalog for KDE `systemsettings`/`Info Center` UI strings.
  - Maps English `msgid` values to Malayalam `msgstr` values for C++ and QML surfaces (module dialogs, navigation, search/runner text, app metadata).

- **Important symbols / configuration**
  - Header metadata defines locale and tooling: `Language: ml`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Weblate 4.7.2`.
  - `#, kde-format` marks KI18n/KDE formatting-aware strings.
  - `msgctxt` is used to disambiguate meaning (for translator names/emails and UI-context-sensitive labels like Back/search results).
  - Source references (`#: app/...`, `runner/...`, `qml/...`) tie entries to concrete code locations.
  - `#~` entries are obsolete/removed strings retained as history; not part of active runtime translations.

- **Dependencies**
  - gettext PO toolchain (`msgmerge`, `msgfmt`) and KDE KI18n extraction/consumption.
  - Upstream source string stability in `app/*.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.
  - Weblate/localization workflow for ongoing updates.

- **Integration role**
  - Loaded by KDE localization at runtime to render Malayalam UI.
  - Supports both System Settings shell text and module-level prompts (apply/discard, navigation, descriptions, launcher/runner descriptions).

- **Risks / quality signals**
  - **Staleness risk:** `POT-Creation-Date` is 2026-04-25 while `PO-Revision-Date` is 2021-09-26, suggesting backlog against current template.
  - **Incomplete translation risk:** active entries with empty `msgstr` (e.g., “Scrollable area”, “Show Inapplicable Pages”, “Report a Bug in the Current Page…”).
  - **Fuzzy risk:** several `#, fuzzy` entries indicate potentially outdated or low-confidence translations after source-text changes.
  - **UX consistency risk:** when untranslated/fuzzy, runtime may fall back to English, mixing languages in UI.

- **Study notes**
  - Prioritize non-obsolete active entries that are empty/fuzzy, especially user-facing action labels and accessibility/help text.
  - Re-validate context-sensitive strings (`msgctxt`) to avoid literal but semantically wrong Malayalam wording.
  - Obsolete `#~` block is useful for terminology reuse but should not be treated as current coverage.


