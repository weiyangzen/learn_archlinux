# Research: sources/desktop/kwin/po/nl/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011095-e8415d3074d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/docs/kcontrol/kwinscreenedges/index.docbook`

### Purpose
Dutch DocBook help page for KDE System Settings module **Schermranden** (KWin screen edges). It explains how users assign actions/effects to screen edges/corners and tune activation behavior.

### Important symbols / configuration
- Document metadata:
  - `<article id="kwinscreenedges" lang="&language;">`
  - `<date>2023-01-30</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`
- Localization/entity setup:
  - DocBook doctype `kdedbx45.dtd`
  - `% Dutch "INCLUDE"` language entity toggle
- User-facing configurable options documented:
  - Edge/corner action assignment via context menu
  - Dependency on enabled effects in **Bureaubladeffecten** (Workspace/Window Management)
  - Tiling/snap-related options (`Maximaliseren...`, `Tegels...`, `Start kwart tegels in:`)
  - Fullscreen suppression option (`Actief blijven wanneer vensters volledig scherm zijn`)
  - Desktop switching at edge (`Bureaublad omschakelen aan rand`)
  - Timing knobs:
    - `Vertraging van activering` (activation delay)
    - `Vertraging van reactivering` (re-activation cooldown)

### Dependencies
- KDE DocBook toolchain and KDE DTD/entity infrastructure.
- Cross-module help link: `help:/kcontrol/kwineffects/index.html` (Desktop Effects docs).
- Conceptual coupling to KWin settings modules:
  - Desktop Effects
  - Window Behavior / Movement tab (magnetic zones).

### Integration role
This file is part of localized (`po/nl`) end-user documentation for KWin control modules. It connects screen-edge behavior to other KWin configuration areas, guiding discoverability across System Settings sections.

### Risks / quality concerns
- Terminology consistency risk across related modules (edge actions vs effects vs tiling labels).
- UI-string drift risk: labels in docs may become outdated when Plasma UI text changes.
- Minor wording/grammar tightness issues in Dutch could reduce clarity (timing and fullscreen-option sentences).

### Study notes
- This is descriptive documentation only; no executable logic.
- For research completeness, compare with the source-language variant to detect translation lag.
- If auditing behavior docs, validate each mentioned label against Plasma 5.27 UI strings and current versions.

