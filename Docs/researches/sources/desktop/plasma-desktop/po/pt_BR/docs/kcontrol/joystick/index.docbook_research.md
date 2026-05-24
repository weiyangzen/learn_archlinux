# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/joystick/index.docbook

Source group: `group-012212-568a5f20e237`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/joystick/index.docbook`

### Purpose
Portuguese (Brazil) DocBook documentation for KDE Plasma System Settings joystick module (`kcm_joystick`). It explains how users inspect device state and run joystick calibration.

### Important symbols / configuration
- Document type: KDE DocBook variant 4.5 (`dtd/kdedbx45.dtd`).
- Entities:
  - `% Brazilian-Portuguese "INCLUDE"` enables pt_BR localization context.
  - `% addindex "IGNORE"` controls index-related inclusion behavior.
- Root metadata:
  - `<article id="joystick" lang="&language;">`
  - Release marker: `Plasma 5.3`
  - Date: `09/04/2015`
- Main section id: `<sect1 id="kcm_joystick">`
- UI labels documented (localized): `Dispositivo`, `Posição`, `Botões`, `Eixos`, `Calibrar`, `Mostrar rastro`, `PRESSIONADO`.
- Screenshot assets referenced:
  - `joystick-main.png`
  - `joystick-calibration.png`

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
- Localization entity setup for Brazilian Portuguese.
- Image files must exist at expected relative paths for rendered docs.
- Semantics assume KDE System Settings joystick KCM behavior and UI text mapping.

### Integration role
- Part of `po/pt_BR` localized documentation tree for Plasma desktop docs.
- Provides user-facing guidance aligned with joystick control module UX (device selection, axis/button monitoring, calibration workflow).
- Acts as translated help content likely surfaced in KDE Help Center / module help integration.

### Risks
- Staleness risk: content targets Plasma 5.3; UI labels/flow may diverge in newer Plasma versions.
- Localization drift: translated strings may no longer match current runtime labels.
- Asset coupling: missing/renamed screenshots would degrade documentation quality.
- Behavioral assumptions (axis min/center/max flow) depend on module implementation stability.

### Study notes
- This file is documentation-only; no executable logic.
- Useful anchors for cross-checking with code/UI:
  - `id="kcm_joystick"` section.
  - Calibration sequence description (min -> center -> max).
- If auditing localization quality, compare translated `guilabel`/`guibutton` terms against current pt_BR UI strings in the joystick KCM.

