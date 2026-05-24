# Research: sources/desktop/systemsettings/po/zh_TW/systemsettings.po

Source group: `group-017652-d30de7535585`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/zh_TW/systemsettings.po`

**Purpose**
- Traditional Chinese (`zh_TW`) localization catalog for KDE `systemsettings` / `Info Center` UI.
- Maps English source strings (`msgid`) to translated output (`msgstr`) for runtime display.

**Important symbols/configuration**
- PO header metadata defines translation lifecycle and tooling:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Lokalize 26.03.70`
- `msgctxt` is used to disambiguate identical source text by context.
- Source references (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) tie strings to C++/QML call sites.
- Obsolete entries are retained with `#~` for history/migration context.

**Dependencies**
- GNU gettext PO format conventions.
- KDE i18n extraction/lookup pipeline (`kde-format` markers).
- Upstream source templates (`.pot`) generated from C++/QML files.

**Integration role**
- Loaded by KDE localization at runtime so System Settings and Info Center surfaces show Traditional Chinese labels, prompts, actions, and CLI/help text.
- Covers multiple UI layers: core app (`main.cpp`), module view dialogs, QML pages, and KRunner module descriptions.

**Risks**
- Header date mismatch risk: template date is newer than translation revision, so newer strings may be untranslated or fallback to English.
- Context-sensitive strings can be mistranslated if `msgctxt` is ignored in review.
- Obsolete `#~` entries may create confusion during maintenance if mistaken for active strings.
- UX consistency risk from terminology drift across modules (e.g., “設定/模組/頁面” phrasing).

**Study notes**
- High-value strings to verify first are behavioral prompts and destructive actions (unsaved changes, apply/discard, relaunch).
- Check cross-surface naming consistency for `System Settings`, `Info Center`, and navigation actions (`Back`, menu labels).
- Review CLI-oriented strings (`List all possible modules`, arguments/help text) separately from GUI phrasing, since tone and precision needs differ.

