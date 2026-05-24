# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/mouse/index.docbook

Source group: `group-012245-38fa1632e88b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/mouse/index.docbook`

### Purpose
Russian DocBook documentation page for the KDE Plasma Mouse settings module (`Параметры системы` -> mouse/input pointing device options). It explains user-facing behavior for pointer configuration controls.

### Important symbols / configuration
- Document root and metadata:
  - `<article id="mouse" lang="&language;">`
  - `<!ENTITY % Russian "INCLUDE">` language toggle pattern in DTD entity block.
  - `<date>06 апреля 2021 г.</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- UI option labels documented:
  - `Общие` (General)
  - `Мышь для левшей` (left/right button swap)
  - Middle-button emulation via simultaneous left+right press
  - `Скорость курсора` (`term id="peripherals-mouse-acceleration"`)
  - `Режим ускорения`: `Адаптивный` vs `Плоский`
  - Reverse scrolling direction toggle
- Cross-module navigation note:
  - Link to `help:/kcontrol/workspaceoptions/index.html` for single/double click behavior (moved since Plasma 5.13).

### Dependencies
- KDE DocBook stack:
  - Public DTD `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - Local DTD reference `dtd/kdedbx45.dtd`
- KDE entity substitutions used in text/metadata (`&kde;`, `&plasma;`, author entities).
- Help system URI scheme (`help:/...`) for inter-module docs linking.

### Integration role
- Part of `po/ru/docs` localized documentation tree for Plasma Desktop.
- Acts as Russian translation of the mouse KCM help page, surfaced by KDE Help Center/System Settings help integration.
- Uses stable IDs (`mouse`, `peripherals-mouse-acceleration`) that may be referenced by anchors or tooling.

### Risks / maintenance concerns
- Terminology drift risk if KCM UI labels change in newer Plasma versions while localized docs lag.
- Version note (`Plasma 5.21`) and historical note (`5.13`) can become stale and require periodic review.
- Broken cross-help link risk if `workspaceoptions` path or module naming changes.
- Entity/DTD dependency means build/render can fail if packaging omits required DTD/entity definitions.

### Study notes
- This file is descriptive docs only; no executable logic.
- Good candidate for consistency checks against current KCM strings (especially acceleration mode wording and scrolling option names).
- Anchor `peripherals-mouse-acceleration` is a key structural marker for targeted references/search.

