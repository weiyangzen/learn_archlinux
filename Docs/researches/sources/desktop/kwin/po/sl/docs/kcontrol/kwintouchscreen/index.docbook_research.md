# Research: sources/desktop/kwin/po/sl/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-011161-8f2d6989f62a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/kwintouchscreen/index.docbook`

- **Purpose**: Slovenian DocBook user documentation for KWin’s touchscreen edge-gesture settings in System Settings; explains assigning effects to screen edges and how available actions depend on desktop effects configuration.
- **Important symbols/configuration**:
  - DocBook/KDE DTD declaration: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
  - Language/entity setup via internal subset (`% Slovenian "INCLUDE"`) and `lang="&language;"`.
  - Article metadata: title, author (`&Mike.McBride;`), translator credit, date `10.04.2021`, release `Plasma 5.20`, keywords.
  - Internal help link dependency: `help:/kcontrol/kwineffects/index.html`.
- **Dependencies**:
  - KDE documentation entity infrastructure (`&language;`, `&Mike.McBride;`, mail entity expansion).
  - KHelpCenter/help URI resolution for cross-module linking.
  - Runtime behavior described depends on KWin effects configured in “Desktop Effects” under Workspace.
- **Integration role**:
  - Acts as localized (`po/sl`) end-user help content for the touchscreen KCM (`kwintouchscreen`), tied to KWin/KControl docs hierarchy.
  - Bridges two settings modules conceptually: touchscreen edge gestures and desktop/window-management effects.
- **Risks / maintenance concerns**:
  - **Version drift**: references Plasma `5.20`; UI labels/categories may change in later Plasma versions.
  - **Localization consistency**: Slovenian UI terms must stay aligned with current translated strings in actual KCM.
  - **Link fragility**: `help:/kcontrol/kwineffects/index.html` can break if doc paths are reorganized.
- **Study notes**:
  - Functional semantics conveyed: swipe from edge triggers effect; blue square = assigned effect, gray = none.
  - Available context-menu actions are not static; they are gated by enabled effects from the “Window Management” group.
  - Good candidate for cross-check against current KCM behavior and updated docs for Plasma 6-era naming/structure.

