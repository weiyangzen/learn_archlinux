# Research: sources/desktop/kwin/po/fr/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011015-ff512bb9de69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/fr/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- French DocBook user documentation for KWin “Screen Edges” settings in KDE System Settings.
- Explains how active screen edges/corners trigger window-management/desktop effects and how users configure them.

**Important symbols / configuration**
- Doc metadata:
  - `<article id="kwinscreenedges" ...>`
  - `<date>09-04-2021</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization/entity setup:
  - French include entity: `<!ENTITY % French "INCLUDE">`
  - Uses shared entities like `&Mike.McBride;`, translator entities, `&language;`, `&pex;`.
- Key user-facing config concepts documented:
  - Per-edge/per-corner action assignment via context menu.
  - Visual state: blue square = action assigned, gray = none.
  - Dependency on enabled desktop effects.
  - Options described: top-edge maximize, left/right-edge tiling, tiling trigger percentage.
  - Screen-edge desktop switching behavior, including “only when moving windows”.
  - Timing controls: activation delay and reactivation delay.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE help linkage to effects module:
  - `help:/kcontrol/kwineffects/index.html`
- Relies on shared translation/entity definitions from KDE docs toolchain.
- Conceptually tied to KWin effects availability in “Desktop Effects” / “Workspace”.

**Integration role**
- Part of `po/fr` localized documentation tree for KWin control modules.
- Serves as end-user guidance aligned with KWin/Plasma configuration UI behavior.
- Bridges two settings areas for users: screen edges and desktop effects enablement.

**Risks / maintenance concerns**
- Version drift risk: text references Plasma 5.20; behavior/UI labels may change in later Plasma releases.
- Help-link fragility if internal help paths or module IDs change.
- Entity dependency risk: missing/renamed shared entities breaks rendering/build.
- Translation consistency risk if upstream source changes but localized doc is not updated.

**Study notes**
- This file is documentation-only (no executable logic), but it encodes expected UX semantics and cross-module coupling.
- Good reference for mapping KWin edge-trigger features to user-facing terminology in French.
- When auditing behavior changes, compare this text against current KWin edge-actions/effects UI and timing options.

