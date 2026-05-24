# Research: sources/desktop/plasma-workspace/po/fr/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012805-46afd4c9d945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/fr/docs/kcontrol/componentchooser/index.docbook`

### Purpose
French DocBook documentation page for KDE System Settings module **“Applications par défaut”** (Default Applications). It explains what “components” are and how users assign preferred apps for core tasks.

### Important symbols / configuration
- Document type and localization scaffolding:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook 4.5 variant).
  - Internal entities: `%French "INCLUDE"`, `%addindex "IGNORE"`.
- Root metadata:
  - `<article id="default-components" lang="&language;">`
  - `<date>12-01-2022</date>`, `<releaseinfo>Plasma 5.24</releaseinfo>`
  - Author/translator entities (`&Burkhard.Lueck;`, `&traducteurLudovicGrossard;`).
- User-facing configurable component categories documented:
  - Web browser, file manager, email client, terminal emulator, map app, dialer.
- UI behavior documented:
  - Dropdown selection per component.
  - `Autre...` opens `Choisir une application` dialog for manual app selection.

### Dependencies
- KDE DocBook DTD (`dtd/kdedbx45.dtd`).
- KDE documentation entity sets/macros (`&kde;`, author/translator entities, `&language;`).

### Integration role
- Acts as localized help content for Plasma’s component chooser KCM (`kcontrol/componentchooser` docs).
- Bridges UI labels/actions and user understanding of default-component routing used by other KDE apps.

### Risks
- **Localization drift risk**: French labels (`Autre...`, `Choisir une application`) may go stale if UI text changes.
- **Feature mismatch risk**: Listed component types can become outdated if module adds/removes categories.
- **Metadata aging**: Release marker `Plasma 5.24` may reduce clarity for newer Plasma versions.

### Study notes
- This file is descriptive documentation only; no executable logic.
- Key maintenance focus is synchronization with actual KCM UI strings and supported component list.
- Entity-based author/translation setup indicates this file participates in a broader KDE docs localization pipeline.

