# Research: sources/desktop/systemsettings/po/id/systemsettings.po

Source group: `group-017590-4c83b90a782b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/id/systemsettings.po`

### Purpose
Indonesian (`Language: id`) gettext catalog for KDE System Settings / Info Center UI text. It localizes strings from C++ and QML sources (`app/*.cpp`, `app/qml/*.qml`, `runner/*.cpp`) so runtime UI and runner metadata appear in Indonesian.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2023-01-13` (translation file older than template snapshot)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 22.12.1`
- Translator identity placeholders are filled via:
  - `msgctxt "NAME OF TRANSLATORS"`
  - `msgctxt "EMAIL OF TRANSLATORS"`
- Context-sensitive entries use `msgctxt` (e.g., button/back semantics and no-results semantics), which is important for disambiguation.
- Quality/state markers present:
  - `#, fuzzy` on some entries (needs review).
  - Empty `msgstr` exists for at least one active string (`"Scrollable area"`).
  - `#~` obsolete entries retained for historical reference.

### Dependencies
- GNU gettext PO pipeline (`msgid`/`msgstr`, plural handling).
- KDE i18n extraction/merge workflow (source references and `kde-format` flags).
- Runtime consumers in System Settings app/QML and KRunner plugin text surfaces.

### Integration role
Acts as the Indonesian localization layer for:
- Application identity and about/credits strings.
- Module UX actions (apply/reset/back/search/no results).
- Settings options and bug-report action labels.
- Runner description and category labels (`System Settings`, `System Information`).

### Risks
- **Staleness risk:** `PO-Revision-Date` predates current POT date, so newer source strings may be untranslated or outdated.
- **Coverage risk:** empty translation (`msgstr ""`) means fallback to source language in UI.
- **Accuracy risk:** `fuzzy` translations may be semantically outdated after source text changes.
- **Consistency risk:** mixed style choices (e.g., product-name translation strategy, punctuation/ellipsis forms) can cause uneven UX tone.
- **Maintenance noise:** many obsolete `#~` entries increase review burden if not periodically cleaned.

### Study notes
- Prioritize reviewing `fuzzy` and empty `msgstr` entries first; they are highest user-visible quality gaps.
- Compare active strings against latest template using source references for intent validation.
- Keep `msgctxt` distinctions intact when editing to avoid wrong translation reuse.
- Verify terminology consistency across “System Settings” vs “Info Center” surfaces and action labels.

