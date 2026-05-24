# Research: sources/desktop/kwin/po/ru/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-011137-d047df46fbb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/kwintouchscreen/index.docbook`

**Purpose**
- Russian DocBook help page for the KWin/KCM **Touchscreen** settings UI.
- Explains how edge-to-center swipe gestures trigger effects, and how users assign effects per screen edge.

**Important symbols / configuration**
- `<article id="kwintouchscreen" lang="&language;">`: stable doc identity plus language indirection via entities.
- DTD/ENTITY setup:
  - KDE DocBook variant `kdedbx45.dtd`
  - `% Russian "INCLUDE"` for language selection in this localized source.
- Metadata anchors:
  - `<date>10 апреля 2021 г.</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Cross-module help link:
  - `help:/kcontrol/kwineffects/index.html` to the **Effects** module.
- User-facing state model described textually:
  - Blue edge square = effect assigned.
  - Gray edge square = no effect assigned.

**Dependencies**
- KDE documentation toolchain for DocBook 4.5-based variant.
- KWin System Settings modules:
  - Touchscreen edge actions UI.
  - Effects configuration (especially “Window Management” effect availability).
- Localization metadata/authorship conventions used in KDE `po/ru` docs.

**Integration role**
- Acts as localized end-user guidance tied to KCM behavior.
- Connects touchscreen gesture configuration with effect availability from the separate Effects module, clarifying why context-menu items vary.

**Risks / maintenance concerns**
- **Version drift:** text is pinned to Plasma 5.20; behavior/UI may differ in newer Plasma releases.
- **Cross-page coupling:** if `kwineffects` help path or category labels change, this page can become partially misleading.
- **Localization consistency:** translated labels must stay aligned with actual UI strings to avoid navigation confusion.

**Study notes**
- This file is documentation-only (no executable logic), but it captures functional UX contracts:
  - Per-edge assignment workflow.
  - Visual status indicators.
  - Dependency on enabled effects.
- Useful when mapping KCM docs to runtime feature gating in KWin effects.

