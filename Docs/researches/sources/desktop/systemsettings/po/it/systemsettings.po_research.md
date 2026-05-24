# Research: sources/desktop/systemsettings/po/it/systemsettings.po

Source group: `group-017594-1fc80ff6f404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/it/systemsettings.po`

### Purpose
Italian localization catalog for KDE System Settings / Info Center UI strings. It maps source `msgid` texts (from C++/QML) to Italian `msgstr`, including runtime UI labels, actions, prompts, and metadata shown in app/runner contexts.

### Important symbols and configuration
- PO header fields:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-29`
  - `Language: it`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.1`
- Translation keys use:
  - `msgid` / `msgstr` pairs for normal strings.
  - `msgctxt` for disambiguation (e.g., translator metadata, button semantics).
  - `msgid_plural` entries (some now in obsolete block).
- Source references (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) indicate where each string is consumed.

### Dependencies
- GNU gettext PO format tooling.
- KDE localization pipeline (KI18n + extraction from C++/QML via `kde-format` comments/context).
- Upstream source string stability in:
  - `app/main.cpp`, `ModuleView.cpp`, `SettingsBase.cpp`, QML pages, KRunner plugin.

### Integration role
Acts as the Italian language resource loaded at runtime when locale is `it`, affecting:
- App identity strings (“System Settings”, “Info Center”).
- UX-critical prompts (unsaved changes/apply-discard flow).
- Navigation/search/no-results labels.
- KRunner module discovery description text.

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`; likely some newer template strings may be missing until next sync.
- Large obsolete (`#~`) block suggests UI/history churn; potential for translator drift if similar strings reintroduced.
- Translator metadata contains `feus73@gmail.com,,` (double comma) in `EMAIL OF TRANSLATORS`; minor hygiene issue.
- Any source `msgid` change invalidates mapping until merged/retranslated.

### Study notes
- Focus review on high-impact interaction strings:
  - Unsaved-changes dialog, apply/reset actions, search/no-results messaging.
- Compare against current POT for untranslated/fuzzy entries (none shown in this excerpt, but date mismatch warrants check).
- Obsolete entries provide useful historical context of removed views/features (Icon/Sidebar/Tree view era), helpful when tracing UI evolution.

