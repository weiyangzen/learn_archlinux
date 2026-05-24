# Research: sources/desktop/kwin/po/ca/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-010968-042ddd2c9110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ca/docs/kcontrol/kwinscreenedges/index.docbook`

### Purpose
Catalan DocBook user documentation for KDE System Settings module **KWin Screen Edges** (`kwinscreenedges`). It explains how active screen edges/corners trigger desktop/window-management effects and how related timing/fullscreen behavior settings work.

### Important symbols and configuration
- DocBook metadata:
  - `article id="kwinscreenedges"` and localized title `Vores de la pantalla`.
  - `<date>30 de gener de 2023</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`.
- Localization/DTD entities:
  - `<!DOCTYPE ... kdedbx45.dtd ...>`
  - `% Catalan "INCLUDE"` indicates language variant wiring.
  - Uses shared KDE entities (`&Mike.McBride;`, `&traductor.Antoni.Bella;`, `&pex;`), so entity catalogs must resolve.
- Cross-module settings described to users:
  - Edge/corner action assignment via contextual menu.
  - Dependency on enabled effects in `help:/kcontrol/kwineffects/index.html` (Desktop Effects).
  - Tiling/snap-related options: maximize on top edge, tile on left/right, quarter-tiling trigger area percentage.
  - Behavior toggles and timing:
    - Keep edges active in fullscreen.
    - Desktop switching at edges.
    - Activation delay and reactivation delay.

### Dependencies
- KDE DocBook toolchain (`kdedbx45.dtd`) and entity definitions from KDE docs infra.
- Other KWin/KCM modules referenced by help links and labels:
  - Desktop Effects (`kwineffects`)
  - Window Behavior → Movement
- Semantic correctness depends on Plasma/KWin UI labels matching translated strings.

### Integration role
- Acts as end-user help content for the **Screen Edges** KCM in Catalan locale.
- Bridges UI options across multiple KWin configuration modules, guiding discoverability of related features (effects, snapping, desktop switching).

### Risks / maintenance concerns
- **UI drift risk:** labels/options may change after Plasma 5.27; help text can become stale.
- **Cross-reference fragility:** `help:/...` target paths must remain valid.
- **Translation consistency:** technical terms (tiling/snap/present windows) must stay aligned with current Catalan UI translations.
- **Entity resolution risk:** missing or changed shared entities will break doc build.

### Study notes
- For source research, pair this file with:
  1. The corresponding KCM implementation (screen edges settings backend/UI).
  2. `kwineffects` docs to map which effects populate the context menu.
  3. Locale siblings (`po/*/docs/.../kwinscreenedges/index.docbook`) to detect translation-only vs behavior-text differences.

