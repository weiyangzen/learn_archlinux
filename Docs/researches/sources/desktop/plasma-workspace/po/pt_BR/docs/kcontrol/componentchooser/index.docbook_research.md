# Research: sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012958-54eb099c7303`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/componentchooser/index.docbook`

### Purpose
Portuguese (Brazil) DocBook user documentation for KDE Plasma’s **Default Applications** (`componentchooser`) System Settings module. It explains what “components” are (web browser, file manager, mail client, terminal emulator, map, dialer) and how users select defaults.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD contract.
- Entity toggles in internal subset:
  - `% addindex "IGNORE"` (index-generation behavior)
  - `% Brazilian-Portuguese "INCLUDE"` (language include switch)
- `<article lang="&language;" id="default-components">`: language injected via entity; stable anchor/id for this doc topic.
- Metadata fields:
  - `<date>12/01/2022</date>`
  - `<releaseinfo>Plasma 5.24</releaseinfo>`
- KDE entity references in text: `&kde;`, `&Burkhard.Lueck;`, etc., relying on shared entity catalogs.

### Dependencies
- KDE DocBook toolchain and DTD: `kdedbx45.dtd`.
- Shared entity definitions for language and author macros.
- Plasma documentation packaging pipeline that pulls localized docs from `po/pt_BR/docs/...`.

### Integration role
Acts as localized end-user guidance corresponding to the **Component Chooser** KCM UI. It does not implement behavior; it documents expected UI flow (“select from combo box” or choose “Other...” to open app picker), aligning user understanding with module capabilities.

### Risks
- **Version drift**: content is tagged `Plasma 5.24`; current UI/options may differ in newer Plasma versions.
- **Localization drift**: translated strings may diverge from current UI labels, especially menu/button text (`Outro...`, `Escolher aplicativo`).
- **Entity fragility**: broken/shared entity definitions can fail doc build or render placeholders incorrectly.

### Study notes
- This is a **documentation artifact**, not executable source.
- For behavior analysis, pair with the actual KCM implementation (`componentchooser` code) and desktop defaults resolver logic.
- Useful checkpoints when auditing docs:
  - list of configurable component types
  - wording of manual app selection flow
  - consistency with current System Settings labels in pt_BR.

