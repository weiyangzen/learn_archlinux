# Research: sources/desktop/kwin/po/es/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011000-d23caa235152`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/es/docs/kcontrol/kwinscreenedges/index.docbook`

### Purpose
Spanish DocBook user documentation for KWin’s **Screen Edges** settings page in System Settings. It explains how active screen edges/corners trigger window-management effects and how related timing/fullscreen behavior options work.

### Important symbols and configuration
- Document metadata:
  - `<article id="kwinscreenedges" ...>`
  - `<date>2023-01-30</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
- Localization wiring:
  - DocBook entity setup includes `% Spanish "INCLUDE"` and `lang="&language;"` (language resolved through shared entities/tooling).
- Key UI options described (via `<guilabel>`):
  - Edge action assignment through contextual menu on edge/corner squares (blue = assigned, gray = unassigned).
  - Effect availability depends on **Desktop Effects** (`help:/kcontrol/kwineffects/index.html`) and selected window-management effects.
  - Tiling/maximize behavior:
    - Maximize when dragged to top edge.
    - Tile when dragged to left/right edge.
    - Quarter-tiling activation region percentage.
  - Fullscreen interaction:
    - “Remain active when windows are fullscreen” toggle.
  - Desktop switching and timing:
    - “Switch desktop on edge”.
    - Activation delay (`Retardo de activación`).
    - Reactivation delay (`Retardo de reactivación`).
- Cross-module tip references **Window Behavior → Movement** stickiness zones settings.

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE help URL scheme (`help:/...`) and linked KWin docs/modules.
- KWin/Plasma settings modules and effect names must stay aligned with actual UI strings/features.

### Integration role
Part of KDE’s localized documentation tree (`po/es/...`) for KWin control modules. Serves end-user guidance and links behavior across:
- Screen edges config
- Desktop effects config
- Window movement/stickiness config

### Risks
- **Translation drift**: UI labels/effect names may change across Plasma releases; this file is pinned to Plasma 5.27 context.
- **Cross-doc coupling**: broken or outdated `help:/kcontrol/kwineffects/index.html` target would reduce navigability.
- **Behavior ambiguity**: statements like desktop switching “for example, only when moving windows” may require strict UI parity to avoid user confusion.

### Study notes
- This is descriptive, not executable source; research value is in mapping settings semantics and inter-module dependencies.
- Useful anchor for understanding KWin edge-trigger UX and timing semantics before inspecting implementation/config keys in KWin code.

