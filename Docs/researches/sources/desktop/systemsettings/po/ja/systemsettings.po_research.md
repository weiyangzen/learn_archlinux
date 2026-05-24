# Research: sources/desktop/systemsettings/po/ja/systemsettings.po

Source group: `group-017596-9647641d6a02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/po/ja/systemsettings.po`

- **Purpose**: Japanese localization catalog for KDE `systemsettings`/`Info Center` UI strings. It maps English `msgid` values to Japanese `msgstr` values used in app UI, QML pages, runner descriptions, and module dialogs.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date` (`2026-04-25`), `PO-Revision-Date` (`2026-02-21`), translator/team fields.
  - Locale behavior: `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`.
  - KDE-specific flags: `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`, `#, kde-format`.
  - Context-sensitive entries via `msgctxt` (e.g., translator metadata, button/context disambiguation).
  - Source references (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) show where each string is consumed.
- **Dependencies**:
  - Depends on upstream POT extraction from C++/QML sources in `app/` and `runner/`.
  - Consumed by KDE i18n tooling/runtime (PO -> MO/catalog loading) and UI rendering code.
  - Placeholder handling depends on Qt/KDE formatting (`%1` in external app launch/relaunch strings).
- **Integration role**:
  - Provides Japanese text for core navigation/actions (`Back`, `Show menu`, `Apply Settings`), configuration flow warnings, module discovery text, and app identity strings (`System Settings`, `Info Center`).
  - Helps keep command/runner and GUI terminology consistent across C++ widgets and QML pages.
- **Risks**:
  - Placeholder/format drift risk (`%1`, punctuation, line breaks) can break runtime substitution or awkward UI text.
  - Accelerator marker conflicts (`&`) can cause duplicate shortcuts in translated menus.
  - Potential translation lag: POT date is newer than PO revision date, so some upstream string changes may be pending.
  - Terminology inconsistency risk (`System Settings` translated as `KDE システム設定`; `Info Center` as `情報センター`) if project style changes.
- **Study notes**:
  - Verify fuzzy/obsolete coverage against latest POT during research run.
  - Spot-check high-impact workflow strings (unsaved-changes prompt, apply/discard actions, runner description) for clarity and consistency.
  - Confirm Japanese UI fit for short controls (`Back`, `Sidebar`, `Most Used`) in constrained layouts.

