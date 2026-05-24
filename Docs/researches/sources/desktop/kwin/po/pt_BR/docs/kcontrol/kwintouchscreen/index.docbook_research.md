# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-011124-e886a7efa0e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwintouchscreen/index.docbook`

### Purpose
Brazilian Portuguese DocBook page for KWin System Settings touchscreen edge-swipe gestures. It explains how users assign desktop effects to screen edges and how available actions depend on enabled window-management effects.

### Important symbols / configuration
- `article id="kwintouchscreen"`: stable doc identifier for this module.
- `lang="&language;"` with `<!ENTITY % Brazilian-Portuguese "INCLUDE">`: language selection is driven through DocBook entity setup rather than hardcoded `pt_BR`.
- Metadata:
  - `<title>`: “Gestos da tela sensível ao toque”
  - `<date>`: `10/04/2021`
  - `<releaseinfo>`: `Plasma 5.20`
  - translator credit (`Marcus Gama`) present.
- Content semantics:
  - Edge squares: blue = effect assigned, gray = none.
  - `ulink url="help:/kcontrol/kwineffects/index.html"` links to Desktop Effects help page.

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE help URL scheme (`help:/...`) and existence of the `kwineffects` documentation target.
- Runtime feature dependency described in text: available context-menu entries depend on enabled effects in Desktop Effects (Workspace → Window Management group).

### Integration role
Acts as localized end-user documentation for the touchscreen gestures KCM, bridging UI behavior (edge assignment) with prerequisite feature activation in the Desktop Effects module.

### Risks
- Version drift: references `Plasma 5.20`; UI labels/paths may differ in later Plasma versions.
- Link integrity risk if `help:/kcontrol/kwineffects/index.html` moves/renames.
- Localization consistency risk if upstream English source changes and this translation is not updated.

### Study notes
- This file is documentation-only; no executable logic.
- For source-trace research, pair it with:
  - touchscreen gestures KCM implementation (edge binding UI/state),
  - Desktop Effects KCM docs and effect registration list,
  - help center mapping for `help:/kcontrol/...` routes.

