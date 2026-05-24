# Research: sources/desktop/systemsettings/po/sr@ijekavianlatin/systemsettings.po

Source group: `group-017636-b062efd9fdba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/sr@ijekavianlatin/systemsettings.po`

### Purpose
Serbian (Ijekavian Latin, `sr@ijekavianlatin`) localization catalog for KDE System Settings / Info Center UI strings. It maps English `msgid` text from code/QML to localized `msgstr` values.

### Important symbols and configuration
- PO header metadata defines locale and tooling:
  - `Language: sr@ijekavianlatin`
  - `Plural-Forms: nplurals=4; ...` (critical for Serbian plural logic)
  - `X-Text-Markup: kde4`, `X-Accelerator-Marker: &`, `X-Generator: Lokalize 1.5`
- Source anchors (`#: app/main.cpp:...`, `app/qml/...`) tie strings to exact code locations.
- Context markers:
  - `msgctxt` used for translator disambiguation and UI semantics.
  - `#, kde-format` indicates KDE formatting expectations.
  - `#, fuzzy` marks uncertain/needs-review translations.
- Obsolete entries (`#~`) preserve old strings for translator history.
- Some strings use Serbian grammar post-processing syntax (e.g. `|/|` variants), which depends on KDE Serbian localization tooling conventions.

### Dependencies
- Gettext PO processing toolchain.
- KDE i18n extraction/merge workflow (`POT-Creation-Date` shows template refresh cadence).
- Runtime KDE translation loading for System Settings and runner plugin strings.

### Integration role
This file is part of the locale pack consumed at build/install/runtime to localize:
- Main app labels and descriptions (`System Settings`, `Info Center`).
- Module UI actions (`Apply Settings`, `Back`, search-no-results text).
- KRunner plugin description strings (`runner/systemsettingsrunner.cpp`).

### Risks
- Staleness: `PO-Revision-Date` is 2017 while POT is from 2026-04-25; likely drift.
- Coverage gaps: multiple `msgstr ""` untranslated entries.
- Quality uncertainty: `fuzzy` entries may be outdated or semantically off.
- Terminology inconsistency risk between “System Settings” vs “System Information” contexts.
- If special Serbian grammar markers are mishandled by tooling, output text can degrade.

### Study notes
- Prioritize reviewing untranslated and `fuzzy` entries first.
- Validate plural behavior with Serbian test cases (`1`, `2-4`, `5+`, teens edge cases).
- Cross-check terminology consistency against current KDE UI/UX wording.
- Useful reference path: [systemsettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/systemsettings/po/sr@ijekavianlatin/systemsettings.po).

