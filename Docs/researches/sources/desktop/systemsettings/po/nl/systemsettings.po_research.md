# Research: sources/desktop/systemsettings/po/nl/systemsettings.po

Source group: `group-017613-9decac0d2ddc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/nl/systemsettings.po`

### Purpose
Dutch (`nl`) localization catalog for KDE System Settings / Info Center UI text. It maps source `msgid` strings from C++/QML/runner components to Dutch `msgstr` values so runtime i18n can render translated labels, prompts, metadata, and CLI/help text.

### Important Symbols and Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 25.12.1`
- Translator identity fields via `msgctxt`:
  - `NAME OF TRANSLATORS`
  - `EMAIL OF TRANSLATORS`
- Context-sensitive entries use `msgctxt` (example: search-no-results and back-button semantics).
- Source references (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) tie strings to code locations.
- Obsolete strings are retained with `#~` for historical context and potential reuse.

### Dependencies
- GNU gettext PO tooling and KDE i18n extraction/merge pipeline.
- KDE frameworks runtime translation loader (kde-format aware).
- Upstream template (`.pot`) generated from referenced C++/QML sources.

### Integration Role
- Provides user-visible Dutch text across:
  - App identity (`System Settings`, `Info Center`)
  - Navigation (`Back`, `Show menu`, `Sidebar`, `Most Used`)
  - Actions and warnings (unsaved changes, apply/discard flow)
  - Search/runner descriptions
  - Attribution/help text in app metadata
- Pluralization setup supports item-count strings (mostly in obsolete block now).

### Risks
- Header dates indicate POT is newer than PO revision; untranslated/new strings may exist elsewhere in full file lifecycle.
- Terminology consistency risk between active and obsolete entries (e.g., historical “Systeeminstellingen” phrasing variants).
- Context misuse risk if similar English strings lack/lose `msgctxt`, causing wrong Dutch choice in UI.
- Quality drift risk in long-lived catalogs with many `#~` entries if cleanup is not maintained.

### Study Notes
- Useful file for tracing UI text ownership back to exact source modules (`main.cpp`, `ModuleView.cpp`, QML pages, KRunner plugin).
- `#~` block documents product UX/history (view modes, intro/help wording removed over time).
- Good candidate for localization QA checks:
  - Placeholder integrity (`%1`, `:q:`)
  - Line-break preservation in multi-line warnings
  - Terminology consistency for “module/page/settings” across app and runner surfaces.

