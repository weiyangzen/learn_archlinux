# Research: sources/desktop/kwin/po/de/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-010985-5c7e27bb1836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/de/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- German DocBook user documentation for the KWin/System Settings module **“Bildschirmränder”** (screen edges / hot corners).
- Explains how users assign actions/effects to screen edges and tune trigger timing/behavior.

**Important symbols / configuration**
- DocBook metadata:
  - `<article id="kwinscreenedges" lang="&language;">`
  - `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Translator credit for German localization.
- DTD/entity setup:
  - KDE DocBook variant `kdedbx45.dtd`
  - `%German "INCLUDE"` indicates language inclusion in this localized file.
- Key user-facing options described:
  - Edge action assignment via context menu (blue = assigned, gray = none).
  - `Aktivierungsverzögerung` (activation delay).
  - `Reaktivierungsverzögerung` (re-activation cooldown).
  - `Rand für Arbeitsflächenwechsel` (edge behavior for virtual desktop switching).
  - Behavior toggles for maximize/tiling by dragging to top/left/right edges.

**Dependencies**
- Depends on KDE DocBook toolchain/entities (`&Mike.McBride;`, `&eg;`, `&language;`).
- Cross-module dependency via help link:
  - `help:/kcontrol/kwineffects/index.html` (workspace/window-management effects availability controls context menu entries).

**Integration role**
- Part of `po/de` localized documentation tree for KWin.
- Connects Screen Edges settings with the Effects module, guiding users that available edge actions are gated by enabled desktop effects.

**Risks / maintenance concerns**
- Terminology drift risk if UI labels change (German strings in `<guilabel>` may become stale).
- Behavioral docs may desync from actual KWin features across Plasma releases (file states Plasma 5.20 context).
- Help-link or module-category naming changes can break navigational accuracy.

**Study notes**
- This file is descriptive UX documentation, not executable config/schema.
- Good anchor points for further research: corresponding English source doc and current KWin settings UI to validate label/feature parity.

