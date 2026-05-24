# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/joystick/index.docbook

Source group: `group-012113-e5e1450b0b7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/joystick/index.docbook`

**Purpose**
- Italian DocBook manual page for KDE/Plasma System Settings joystick module (`kcm_joystick`).
- Explains how users inspect device path, axis/button states, and run joystick calibration.

**Important symbols / configuration**
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook variant; validation/rendering depends on KDE doc toolchain.
- Entities:
  - `% Italian "INCLUDE"`: enables Italian localization context.
  - `% addindex "IGNORE"`: disables index additions in this file.
- Root metadata:
  - `<article id="joystick" lang="&language;">`
  - `<date>2015-04-09</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`
- Main section id: `<sect1 id="kcm_joystick">`.
- UI labels documented: `Dispositivo`, `Posizione`, `Pulsanti`, `Assi`, `Calibra`, `Mostra traccia`, `PREMUTO`.
- Image assets referenced:
  - `joystick-main.png`
  - `joystick-calibration.png`

**Dependencies**
- KDE documentation DTD (`kdedbx45.dtd`) and entity resolution for `&language;`.
- Localized documentation build system (likely KDE l10n/doc packaging pipeline).
- Presence of referenced PNG files for complete rendered docs.

**Integration role**
- User-facing help content tied to Plasma joystick KCM behavior and terminology.
- Acts as localized counterpart of upstream/base docs; should stay semantically aligned with module UI/workflow.
- Supports supportability/usability by documenting calibration procedure and status interpretation.

**Risks / maintenance concerns**
- Potential translation drift from current UI strings or changed calibration flow since tagged `Plasma 5.3` (2015).
- Grammar/wording issue in title: `Calibra di controller di gioco` appears incorrect Italian phrasing, may reduce professionalism/clarity.
- If image filenames or install paths changed, screenshots may break in generated docs.
- Hardcoded wording around axis values/behavior may become inaccurate for newer input stacks.

**Study notes**
- This is documentation/localization content only; no executable logic.
- Key review axis for future research: compare with current joystick KCM UI labels and upstream English source to detect stale localization.
- Verify whether docbook entities/DTD usage is consistent with other `po/it/docs/kcontrol/*` files for build reliability.

