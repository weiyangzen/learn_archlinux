# Research: sources/desktop/systemsettings/po/mk/systemsettings.po

Source group: `group-017605-87d3c8bde865`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/mk/systemsettings.po`

### Purpose
Macedonian (`mk`) gettext catalog for KDE `systemsettings`/Info Center UI strings. It localizes user-facing text from C++ and QML sources (module launcher, settings pages, search/runner text, dialogs, metadata).

### Important symbols and configuration
- Header metadata defines catalog identity and behavior:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2010-02-01` (very old compared to POT date)
  - `Language: mk`
  - `Plural-Forms: nplurals=3; plural=n%10==1 ? 0 : n%10==2 ? 1 : 2;`
- Translation units include:
  - `msgid`/`msgstr` pairs
  - contextual keys via `msgctxt`
  - plural forms via `msgid_plural` and indexed `msgstr[0..2]`
  - `#, fuzzy` markers indicating uncertain/outdated translations
  - obsolete entries prefixed with `#~`
- Source references (`app/main.cpp:...`, `app/qml/...`, `runner/...`) map strings to implementation locations.

### Dependencies
- GNU gettext PO tooling and KDE i18n extraction/merge pipeline.
- Runtime consumers in KDE Frameworks/Qt i18n (`kde-format` hints present).
- Depends on upstream template (`.pot`) updates from `systemsettings` sources.

### Integration role
This file is part of KDE localization assets; it is loaded when Macedonian locale is active to render translated UI labels, prompts, actions, and descriptions across System Settings and related runner integration.

### Risks / quality concerns
- Significant staleness: many new strings from 2026 template are untranslated (`msgstr ""`), causing fallback to English.
- Existing `fuzzy` entries may be semantically wrong until reviewed.
- Old revision metadata suggests maintenance gap; translator/contact data may be outdated.
- Mixed modern and obsolete strings can hide coverage gaps if not audited with `msgfmt --check` and translation stats.

### Study notes
- Prioritize untranslated high-visibility strings (`main.cpp`, `ModuleView.cpp`, QML navigation labels, runner descriptions).
- Review all `fuzzy` entries first; they are likely regression-prone.
- Validate plural behavior carefully (`nplurals=3`) against Macedonian grammar and UI count messages.
- After updates, run PO QA checks (`msgfmt -vc`) and compare against current POT to track completion.

