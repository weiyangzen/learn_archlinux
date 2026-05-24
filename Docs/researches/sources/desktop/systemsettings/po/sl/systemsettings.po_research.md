# Research: sources/desktop/systemsettings/po/sl/systemsettings.po

Source group: `group-017631-5540b89fe79b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/sl/systemsettings.po`

### Purpose
Slovenian (`sl`) gettext catalog for KDE `systemsettings`/`Info Center` UI text. It localizes runtime strings from C++/QML sources (menus, dialogs, actions, CLI/help text, runner descriptions) so the app is usable in Slovenian.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: sl`
  - `X-Generator: Poedit 3.8`
- Plural logic is explicitly defined:
  - `Plural-Forms: nplurals=4; ...` (Slovenian 4-form handling)
- Translator identity fields are populated (`Last-Translator`, `Language-Team`, translator list/email contexts).
- Entries use KDE i18n conventions:
  - `#, kde-format`
  - `msgctxt` for disambiguation (e.g., translators metadata, button/search contexts).
- Contains active translations plus many obsolete historical entries prefixed with `#~`; includes prior fuzzy-marked obsolete text.

### Dependencies
- GNU gettext PO toolchain semantics (`msgid`, `msgstr`, plural forms, contexts).
- KDE localization extraction/runtime (from references like `app/main.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`).
- Upstream template synchronization with generated POT.

### Integration role
- Loaded by KDE localization infrastructure when locale is Slovenian.
- Maps source strings in System Settings modules and related runner components to Slovenian at runtime.
- Helps keep both GUI and command/help text localized consistently across C++ and QML surfaces.

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`, so newer source strings may be untranslated/fallback to English.
- Obsolete (`#~`) and historical fuzzy content can increase maintenance noise and reviewer overhead.
- Terminology consistency risk across “System Settings” vs “Info Center” branding/context if source semantics change.
- Placeholder correctness (`%1`, plural indices) must remain exact; translation edits can break runtime formatting if altered.

### Study notes
- Verify msgids added after 2026-01-28 are covered (diff against current POT).
- Audit high-impact UI strings with placeholders and action labels (`Apply`, `Back`, `Relaunch %1`) for context accuracy.
- Keep an eye on runner/search phrasing quality (`:q:` sentence currently reads awkwardly in Slovenian).
- Consider periodic cleanup/validation pass (`msgfmt --check`) and optional obsolete-entry pruning policy.

