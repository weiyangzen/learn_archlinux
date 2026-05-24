# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/joystick/index.docbook

Source group: `group-011963-a839556a95cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ca/docs/kcontrol/joystick/index.docbook`

**Purpose**
- Catalan DocBook user documentation for the KDE/Plasma “Joystick” (`Controlador de jocs`) System Settings module.
- Explains joystick detection, state visualization, and calibration workflow for end users.

**Important symbols / configuration**
- Root metadata:
  - `<article id="joystick" lang="&language;">`
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` via `dtd/kdedbx45.dtd`
  - Entities: `% Catalan "INCLUDE"`, `% addindex "IGNORE"`
- Main content section:
  - `<sect1 id="kcm_joystick">` (module-specific help section)
- Localization/credits:
  - Translator entity `&traductor.Antoni.Bella;`
  - Release metadata: `<releaseinfo>Plasma 5.3</releaseinfo>`, date `9 d'abril de 2015`
- UI assets referenced:
  - `joystick-main.png`
  - `joystick-calibration.png`

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD/entity resolution.
- External entity definitions (`&language;`, translator entity).
- Screenshot files packaged with the docs.

**Integration role**
- Serves as localized help content for the joystick KCM (`kcm_joystick`) in Plasma desktop documentation.
- Maps directly to UI elements: `Dispositiu`, `Posició`, `Botons`, `Eixos`, `Calibra`, including calibration sequence guidance.

**Risks**
- Version staleness risk: content is explicitly tied to Plasma 5.3 (2015), so labels/behavior may drift from current UI.
- Localization consistency risk if source docs changed but Catalan translation/screenshots were not updated.
- Build/runtime doc rendering risk if required entities or image assets are missing.

**Study notes**
- The functional core is the calibration procedure: move each axis to min → center → max.
- The `Posició` and `Botons/Eixos` descriptions are useful for understanding expected runtime diagnostics in the module.
- `keywordset` indicates search intent in help systems (joystick/controller/calibration terms).

