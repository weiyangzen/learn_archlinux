# Research: sources/input/xkeyboard-config/po/ro.po

Source group: `group-022837-c76eb576dd0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/ro.po`

### Purpose
Romanian gettext catalog for `xkeyboard-config`, translating keyboard model names, layout names, and XKB option descriptions exposed from `rules/base.xml` and `rules/base.extras.xml`.

### Important Symbols / Configuration
- Standard PO header metadata is present:
  - `Project-Id-Version: xkeyboard-config 2.46.99`
  - `POT-Creation-Date: 2026-02-04`
  - `PO-Revision-Date: 2026-02-05`
  - `Language: ro`
  - `Plural-Forms: nplurals=3; ...`
- Core data structure is `msgid` (English source) → `msgstr` (Romanian translation).
- Source references (`#: rules/base.xml:<line>`) map each string back to upstream XML rule entries.
- Contains active entries plus many obsolete `#~` historical translations.
- Includes translator commentary (`# ...`) documenting style choices and revision history.

### Dependencies
- Depends on gettext tooling/format (`msgfmt`, PO parsers).
- Depends on upstream `xkeyboard-config` POT extraction from `rules/base.xml` and `rules/base.extras.xml`.
- Indirect runtime dependency: any XKB consumer that displays localized layout/option names via installed locale catalogs.

### Integration Role
- Supplies Romanian UI text for keyboard configuration selectors.
- Acts as locale-layer data only (no executable logic), but directly impacts discoverability/usability of XKB options for Romanian users.
- Tracks upstream layout/option taxonomy as `xkeyboard-config` evolves.

### Risks
- Translation quality drift risk due to file size and frequent upstream churn.
- Excerpt shows potential inconsistencies/typos (examples visible here): mixed untranslated English entries, spelling/grammar slips, and a few suspicious strings (e.g., likely typo-level anomalies).
- Translator comments include opinionated/political phrasing; not runtime-visible but may affect maintainability/review neutrality.
- Obsolete `#~` entries can create noise during review and make real regressions harder to spot.

### Study Notes
- Validate with strict PO checks (`msgfmt --check`) and terminology consistency passes.
- Prioritize review of high-impact UI categories: layout switching, modifier behavior, Caps/Alt/Win/Ctrl remaps, compose/level chooser options.
- Compare against current POT to identify untranslated/new/fuzzy segments and normalize style across recurring patterns (`“with dead keys”`, `“phonetic”`, `“legacy”`, etc.).

