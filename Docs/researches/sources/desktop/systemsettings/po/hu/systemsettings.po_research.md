# Research: sources/desktop/systemsettings/po/hu/systemsettings.po

Source group: `group-017588-370126c8fc34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/hu/systemsettings.po`

### Purpose
Hungarian (`hu`) gettext catalog for KDE `systemsettings`/`Info Center` UI text. It maps source `msgid` strings from C++/QML/runner code to Hungarian `msgstr` translations for runtime localization.

### Important symbols and configuration
- Header metadata defines catalog identity and tooling:
  - `Project-Id-Version: KDE 4.2`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-05-21`
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 26.04.1`
- Core PO constructs used:
  - `msgid` / `msgstr` translation pairs
  - `msgctxt` for disambiguation (e.g., translator metadata, UI context)
  - Source references (`#: app/main.cpp:...`) tie entries to code locations.
- Contains active entries and many obsolete entries prefixed with `#~` (historical/removed UI strings).

### Dependencies
- GNU gettext PO format and KDE i18n extraction/merge pipeline.
- KDE/Qt localization runtime (`kde-format` markers suggest KI18n formatting rules).
- Source modules referenced: `app/*.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`, `.ui` files.

### Integration role
- Loaded when system locale is Hungarian to localize System Settings and Info Center text, including:
  - App metadata and CLI/help strings
  - Module UI actions (apply/reset/back/search/no-results)
  - Runner/search plugin descriptions
- Ensures user-facing consistency across C++ widgets and QML pages.

### Risks
- Placeholder correctness risk (`%1`, plural forms) if translation diverges from source formatting.
- Context-sensitive strings may mistranslate if `msgctxt` is ignored during edits.
- Obsolete `#~` entries can create maintenance noise and hide real drift.
- If source strings changed post-`POT-Creation-Date`, untranslated/fallback English may appear.

### Study notes
- This file is a localization artifact, not behavior logic; functionality is inferred from referenced source paths.
- Good review focus: placeholder parity, accelerator consistency, and whether recently added UI strings are missing.
- Obsolete blocks indicate historical UI/feature evolution (view modes, handbook/about entries), useful for tracing removed UX surfaces.

