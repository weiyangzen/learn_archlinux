# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/fontinst/index.docbook

Source group: `group-012731-e5c1ff9fbc81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/fontinst/index.docbook`

**Purpose**  
Catalan DocBook user manual page for KDE Plasma Font Management (`fontinst` KCM). It explains end-user workflows: grouping fonts, install/uninstall, enable/disable, filtering, duplicate detection, preview, and downloading new fonts.

**Important symbols/configuration**  
- Document metadata: `<article id="fontinst">`, date `9 d'abril de 2021`, release `Plasma 5.20`.  
- Localization wiring: internal entities (`% Catalan "INCLUDE"`) and translated strings in Catalan.  
- Structural anchors likely used for help navigation/deep links: `kcm_fontinst`, `font-groups`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.  
- UI/action references: install from file, delete icon (`edit-delete.png`), context actions (enable/disable/print/open in viewer/refresh), duplicate search button.

**Dependencies**  
- KDE DocBook DTD variant: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` (`dtd/kdedbx45.dtd`).  
- KDE help/app ecosystem references: `help:/kfontviewer/index.html`, entity `&kfontview;`.  
- Runtime concepts described in docs: FontConfig behavior, admin privileges for system font changes, “Get New Fonts” internet flow.

**Integration role**  
This file is documentation content (not executable logic) that ships localized help for Plasma’s font installer module and aligns UI behavior with user-facing KDE Help documentation.

**Risks**  
- Version drift: text is pinned to Plasma 5.20; UI labels/flows may differ in newer Plasma versions.  
- Translation drift: Catalan terms/button names can desync from current UI strings.  
- Behavior simplification risk: FontConfig duplicate handling and privilege requirements are described at high level and may miss edge cases.

**Study notes**  
- Treat this as localization + UX contract documentation for `fontinst`, useful for verifying expected UI flows and terminology.  
- For implementation truth, cross-check corresponding KCM code and current English source docs to detect outdated instructions.

