# Research: sources/desktop/systemsettings/po/zh_CN/systemsettings.po

Source group: `group-017651-39bd7e477245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/zh_CN/systemsettings.po`

### Purpose
Simplified Chinese (`zh_CN`) localization catalog for KDE System Settings / Info Center UI strings. It maps English source messages (`msgid`) to translated strings (`msgstr`) used across C++ and QML UI.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kdeorg`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese uses single plural form)
  - Crowdin sync fields (`X-Crowdin-*`) indicate translation workflow source.
- Translator identity fields use `msgctxt`:
  - `"NAME OF TRANSLATORS"`, `"EMAIL OF TRANSLATORS"`.
- `#, kde-format` flags indicate KDE i18n formatting conventions.
- `msgctxt` is used for disambiguation (for example search-no-results text, button context).
- Source references (`app/main.cpp:...`, `app/qml/...`, `runner/...`) show where each string is consumed.

### Dependencies
- GNU gettext PO tooling/parsing model (`msgid/msgstr/msgctxt`).
- KDE i18n stack (KI18n / ECM gettext pipeline) and runtime string lookup.
- Upstream source files in `app/`, `app/qml/`, and `runner/` that emit these translatable strings.

### Integration role
Acts as locale data for the `zh_CN` build/runtime package so translated labels, dialogs, actions, and CLI/help text appear in Simplified Chinese in:
- Main app identity (`System Settings`, `Info Center`)
- Navigation/UI actions (`Back`, `Show menu`, `Sidebar`)
- Settings workflow prompts (unsaved changes, apply/reset)
- Runner descriptions and module discovery text.

### Risks
- Header date mismatch suggests potential staleness: `POT-Creation-Date` is 2026-04-25 while `PO-Revision-Date` is 2024-04-22; new/changed source strings may be untranslated.
- Placeholder handling risk (`%1`, `:q:`): mistranslation or token corruption can break runtime text formatting.
- Context-sensitive strings rely on correct `msgctxt`; incorrect or missing context can produce wrong translation reuse.
- UI consistency risk: mixed terminology choices (e.g., “打开/启动”) may reduce UX consistency if not style-guided.

### Study notes
- Prioritize checking untranslated/fuzzy entries against current POT due to date gap.
- Validate placeholder fidelity (`%1`, newline-preserving multi-line strings).
- Review terminology consistency for core navigation and settings actions.
- Compare strings referenced from QML vs C++ to ensure tone and wording remain uniform across UI layers.

