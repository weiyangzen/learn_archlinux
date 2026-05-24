# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/joystick/index.docbook

Source group: `group-012025-711f24dc6ee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/joystick/index.docbook`

### Purpose
Spanish DocBook documentation page for KDE Plasma System Settings joystick module (`kcm_joystick`). It explains joystick/gamepad calibration and how to read device axes/buttons in the UI.

### Important symbols / configuration
- Root and metadata:
  - `<article id="joystick" lang="&language;">`
  - `<!ENTITY % Spanish "INCLUDE">` enables Spanish localization path.
  - `<date>2015-04-09</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>` indicate documentation vintage.
- Main section:
  - `<sect1 id="kcm_joystick">` ties content to the joystick KCM topic.
- UI labels documented (localized):
  - `Dispositivo`, `Posición`, `Botones`, `Ejes`, `Calibrar`, `Mostrar rastro`, `PULSADO`.
- Media references:
  - `joystick-main.png`
  - `joystick-calibration.png`
- DTD and build expectations:
  - DocBook KDE variant: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - External DTD path: `dtd/kdedbx45.dtd`

### Dependencies
- KDE DocBook toolchain and DTD resolution (`kdedbx45.dtd`).
- Localization entity setup (`&language;`, Spanish entity include).
- Screenshot assets must exist at referenced relative paths.
- Downstream KDE documentation packaging/rendering pipeline.

### Integration role
- Acts as end-user help content for the joystick settings module in Spanish locale (`po/es/docs/...`).
- Complements functional KCM code by documenting calibration workflow and UI interpretation (axis values, button mapping, trace behavior).

### Risks
- **Staleness risk:** release metadata is Plasma 5.3-era; current UI/behavior may differ.
- **Terminology drift:** localized labels must exactly match current UI strings to avoid user confusion.
- **Asset fragility:** missing/renamed PNG files would break rendered screenshots.
- **Hardware behavior oversimplification:** text notes axis ranges vary by device, but guidance may still be too generic for modern controllers.

### Study notes
- This is documentation/localization content, not executable logic.
- The most integration-relevant identifiers are `id="joystick"` and `id="kcm_joystick"` plus exact GUI label strings.
- For repo-wide research, pair this file with:
  - English/source DocBook equivalent (to detect translation drift),
  - KCM implementation and UI `.ui`/QML strings (to verify label alignment),
  - docs build config for screenshot asset handling.

