# Research: sources/desktop/plasma-workspace/po/uk/docs/kcontrol/fontinst/index.docbook

Source group: `group-013084-d44a1890cb7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/fontinst/index.docbook`

### Purpose
Ukrainian DocBook user documentation for KDE Plasma’s **Font Management** KCM (`fontinst`). It explains end-user workflows: grouping fonts, install/remove, enable/disable, filtering, duplicate detection, preview, and fetching fonts online.

### Important symbols / configuration
- Doc metadata and localization:
  - `article id="fontinst"`; language via entity setup (`Ukrainian "INCLUDE"` and `lang="&language;"`).
  - Release marker: `Плазма 5.20` (dated 2021-04-09).
- Structural section IDs used for help navigation/anchors:
  - `kcm_fontinst`, `font-groups`, `font-hiding`, `font-list`, `font-filter`, `get-new-fonts`, `font-duplicates`, `font-preview`.
- Predefined logical groups documented:
  - “All Fonts”, “Personal Fonts”, “System Fonts”, “Unclassified”.
- UI action labels documented (Ukrainian translations):
  - Install from file, enable/disable, print, reload, find duplicates, get new fonts, preview modes.
- External/help references:
  - `help:/kfontviewer/index.html`
  - Inline icon reference `edit-delete.png`.

### Dependencies
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE docs entity system (author entities like `&Craig.Drummond;`, app entity `&kfontview;`).
- Runtime concepts described depend on KDE/Plasma font tooling and Fontconfig behavior.

### Integration role
- Acts as localized end-user help for the Plasma font KCM.
- Bridges UI controls to expected behavior (especially permission-sensitive actions and drag/drop group operations).
- Documents interaction between KCM and Fontconfig duplicate resolution behavior.

### Risks / maintenance concerns
- Version drift risk: text is tied to Plasma 5.20; UI labels/workflows may differ in newer Plasma releases.
- Link/resource fragility: `help:/...` targets and `edit-delete.png` must remain valid.
- Translation consistency risk if upstream terminology changes (group names, button labels, preview options).
- Potential user confusion if privilege model/polkit flow changed from what doc describes.

### Study notes
- This file is descriptive documentation only; no executable logic.
- Useful for mapping UI terminology in Ukrainian to functional areas of font management.
- Key behavioral nuance documented: disabling hides fonts from applications without uninstalling; duplicate files can re-expose fonts after partial deletion due to Fontconfig scanning.

