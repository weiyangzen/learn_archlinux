# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/joystick/index.docbook

Source group: `group-012337-4ad1edb2c829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/joystick/index.docbook`

- **Purpose**
  - Turkish DocBook user documentation for the KDE/Plasma joystick control module (`kcm_joystick`).
  - Explains calibration workflow and UI areas: device selection, position graph, buttons, axes, and calibration dialog.

- **Important symbols / configuration**
  - Root: `<article id="joystick" lang="&language;">`
  - DocBook setup: KDE DocBook 4.5 variant DTD (`dtd/kdedbx45.dtd`).
  - Entity toggles:
    - `addindex` set to `IGNORE`
    - `Turkish` set to `INCLUDE`
  - Metadata:
    - `<date>2015-04-09</date>`
    - `<releaseinfo>Plasma 5.3</releaseinfo>`
    - Turkish translator credit present.
  - Main section id: `<sect1 id="kcm_joystick">`
  - Referenced screenshots:
    - `joystick-main.png`
    - `joystick-calibration.png`

- **Dependencies**
  - KDE documentation toolchain that resolves KDE DocBook DTD/entities.
  - Localization entity resolution (`&language;`, Turkish include path).
  - Image assets must exist at expected relative paths for rendered docs.

- **Integration role**
  - Part of `po/tr` localized docs for Plasma Desktop.
  - Provides end-user guidance linked to the joystick KCM UI; helps users verify logical button/axis mapping and perform calibration.

- **Risks / maintenance concerns**
  - Version staleness: tagged for **Plasma 5.3**; UI text/behavior may diverge in newer Plasma.
  - Terminology consistency risk: both “oyun kolu” and “oyun çubuğu” appear; could confuse translation consistency.
  - Asset coupling risk: missing/renamed PNGs will degrade doc rendering.
  - Hardware-path guidance may age if device handling UX changed in newer stacks.

- **Study notes**
  - Good reference for expected joystick calibration flow and user-facing concepts (center/min/max axis handling).
  - Useful anchor ids (`joystick`, `kcm_joystick`) for cross-linking and localization QA.
  - If updating, verify Turkish strings against current KCM labels and refresh screenshots to match current Plasma UI.

