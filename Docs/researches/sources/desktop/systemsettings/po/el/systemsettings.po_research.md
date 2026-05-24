# Research: sources/desktop/systemsettings/po/el/systemsettings.po

Source group: `group-017568-883dd7cb93fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/el/systemsettings.po`

### Purpose
Greek (`el`) localization catalog for KDE System Settings / Info Center UI strings. It maps source `msgid` values from C++/QML code to Greek `msgstr` translations and preserves obsolete history entries for older UI text.

### Important Symbols / Configuration
- PO metadata header:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2024-09-19`
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.08.1`
- Contextual translation keys:
  - `msgctxt` used for disambiguation (e.g., translator identity keys, UI semantic contexts like button/action text).
- Source references (`#: app/...`, `runner/...`) link entries to implementation locations.
- Quality/status markers:
  - `#, fuzzy` indicates potentially outdated/unchecked translations.
  - Empty `msgstr ""` entries indicate untranslated strings.
  - `#~` marks obsolete/deprecated entries retained for history/merge workflows.

### Dependencies
- GNU gettext PO toolchain and KDE i18n workflow (extraction/merge/compile).
- Upstream source string stability in referenced C++/QML files.
- Runtime locale loading in KDE/Qt translation system.

### Integration Role
- User-facing Greek text for core navigation/actions in System Settings and Info Center (module launching, search results, unsaved changes prompts, sidebar labels, etc.).
- Acts as a localization layer only; no behavior logic, but directly affects UX clarity and trust for Greek users.

### Risks
- Drift risk: `POT` is newer than `PO-Revision-Date`, so recently introduced/changed strings may be missing or stale.
- `fuzzy` entries can ship inaccurate wording if not reviewed.
- Untranslated empty entries (seen in at least a few contexts like “Scrollable area”, “Back”, “Show Inapplicable Pages”) can cause fallback-to-English mixed UI.
- Placeholder handling (`%1`, plurals) must remain exact; mistakes can break formatting or grammar.

### Study Notes
- Prioritize review of:
  1. `fuzzy` entries,
  2. empty `msgstr`,
  3. strings with placeholders and plural forms.
- Cross-check modern terminology consistency (“module”, “page”, “settings”) across active (non-`#~`) entries.
- Obsolete `#~` block is useful for historical wording but should not be treated as active UI coverage.

