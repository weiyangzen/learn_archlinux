# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012728-cb88ec09ddd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/componentchooser/index.docbook`

### Purpose
Catalan DocBook help page for KDE Plasma’s **Default Applications** (`componentchooser`) settings module.  
It explains what “components” are (browser, file manager, mail client, terminal emulator, map app, dialer) and how users pick preferred apps, including `Altres...` (“Other...”) manual selection.

### Important Symbols / Configuration
- Document type and KDE DocBook variant:
  - `<!DOCTYPE article PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" ...>`
- Entity toggles:
  - `<!ENTITY % addindex "IGNORE">`
  - `<!ENTITY % Catalan "INCLUDE">` (language-switch mechanism)
- Root metadata:
  - `<article ... id="default-components">`
  - `<date>12 de gener de 2022</date>`
  - `<releaseinfo>Plasma 5.24</releaseinfo>`
- KDE/translation entities used in content:
  - `&kde;`, `&Burkhard.Lueck;`, `&traductor.Antoni.Bella;` (resolved from external entity sets)

### Dependencies
- KDE documentation toolchain that resolves:
  - `dtd/kdedbx45.dtd`
  - shared author/translator/product entities
- Plasma/System Settings module semantics for component categories and UI labels (`Altres...`, app chooser dialog).

### Integration Role
Serves as localized end-user documentation tied to the `kcontrol/componentchooser` UI, likely packaged with Plasma docs and surfaced in Help for Catalan locale (`po/ca/docs/...` path).

### Risks
- **Staleness risk**: `releaseinfo` is Plasma 5.24; UI/options may differ in newer Plasma versions.
- **Localization drift**: translated component names and dialog labels can diverge from live UI strings.
- **Entity fragility**: build/render fails if required KDE entity definitions/DTD paths are missing or changed.

### Study Notes
- This file is descriptive only (no executable logic), but it encodes user-facing contract for component categories.
- For source research, cross-check with:
  - actual `componentchooser` module UI categories and labels,
  - current Plasma version docs,
  - other locale files for consistency and update timing.

