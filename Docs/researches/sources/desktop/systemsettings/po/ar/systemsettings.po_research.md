# Research: sources/desktop/systemsettings/po/ar/systemsettings.po

Source group: `group-017552-0d96be42c7ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ar/systemsettings.po`

### Purpose
Arabic localization catalog for KDE System Settings / Info Center UI strings. It maps source `msgid` text from C++/QML code to Arabic `msgstr` translations, including runtime prompts, labels, actions, and metadata shown in app and runner contexts.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: ar`
  - `Plural-Forms: nplurals=6; ...` (Arabic plural logic)
  - `X-Generator: Lokalize 23.08.5`
- Translator identity fields:
  - `msgctxt "NAME OF TRANSLATORS"` / `EMAIL OF TRANSLATORS`
- Context-aware entries:
  - Uses `msgctxt` for disambiguation (for example search/no-results, button semantics).
- Source anchors:
  - `#: app/main.cpp:...`, `app/ModuleView.cpp:...`, `app/qml/...`, `runner/systemsettingsrunner.cpp:...`
- Obsolete history:
  - Many `#~` entries retained as removed/legacy strings.
  - Some marked `#, fuzzy` in obsolete blocks.

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline (`kde-format` markers).
- Upstream template (`.pot`) generated from referenced C++/QML source files.
- Arabic plural handling correctness depends on gettext plural expression support.

### Integration Role
- Loaded at runtime to render Arabic UI for System Settings and related components.
- Directly affects user-facing UX text for:
  - Navigation (`Back`, `Show menu`)
  - Change handling (`Apply Settings`, unsaved-changes dialog)
  - App identity strings (`System Settings`, `Info Center`)
  - KRunner module discovery text (`systemsettingsrunner`)

### Risks
- `PO-Revision-Date` predates `POT-Creation-Date`, suggesting potential untranslated/new upstream strings if sync is incomplete.
- Inconsistent terminology/style across entries may reduce UX consistency (for example variant wording across legacy vs active strings).
- Obsolete/fuzzy historical entries can confuse maintainers during manual updates if not clearly ignored by tooling.
- Placeholder-bearing strings (`%1`) require strict positional preservation to avoid runtime formatting issues.

### Study Notes
- Focus review on active (non-`#~`) entries first; treat `#~` as historical reference only.
- Verify pluralized Arabic entries whenever `msgid_plural` appears in active catalogs (none active here, but legacy examples exist).
- Cross-check high-impact dialog/action strings in `ModuleView.cpp` and `main.cpp` for tone and terminology consistency.
- Confirm whether post-`2026-04-25` template additions are missing, given the revision/template date gap.

