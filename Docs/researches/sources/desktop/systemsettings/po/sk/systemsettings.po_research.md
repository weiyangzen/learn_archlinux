# Research: sources/desktop/systemsettings/po/sk/systemsettings.po

Source group: `group-017630-d6c679952c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/systemsettings/po/sk/systemsettings.po`

### Purpose
Slovak (`Language: sk`) localization catalog for KDE System Settings / Info Center UI text.  
It maps English `msgid` strings to Slovak `msgstr` strings for C++ and QML surfaces (module launcher, navigation, prompts, runner descriptions, metadata text).

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2023-01-22` (translation revision is older than template date)
  - `Plural-Forms: nplurals=3; ...` (Slovak plural logic)
- Core gettext/KDE constructs:
  - `msgctxt` for disambiguation (e.g., translator labels, UI action context)
  - Source references like `app/main.cpp:72`, `app/qml/...` for traceability
  - `#, kde-format` markers indicating KDE i18n formatting expectations
- Contains many obsolete historical entries prefixed with `#~`, plus some marked `#, fuzzy` in obsolete block.

### Dependencies
- GNU gettext `.po` format and KDE i18n tooling.
- Source-string extraction from referenced C++/QML files under `app/` and `runner/`.
- Runtime localization loading in System Settings/Info Center.

### Integration role
This file is the Slovak language pack input for the `systemsettings` domain; at build/release time it is compiled and consumed so UI text appears localized for Slovak users.

### Risks
- Staleness risk: template date (2026) is newer than Slovak revision (2023), so new/changed strings may be missing or outdated.
- Terminology drift across old vs current UI (“System Settings” vs “Info Center” scopes).
- Obsolete/fuzzy legacy entries may confuse maintenance if not periodically pruned/revalidated.

### Study notes
- Prioritize diffing this file against current POT to identify untranslated or changed `msgid`s.
- Validate placeholder fidelity (`%1`, punctuation, ellipsis style) and contextual correctness where `msgctxt` is present.
- Review key workflow strings (apply/discard changes, navigation, search/no-results) for UX consistency in Slovak.

