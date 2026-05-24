# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/joystick/index.docbook

Source group: `group-012265-c4abf54e0157`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/joystick/index.docbook`

**Purpose**
- Slovenian (`po/sl`) DocBook article for KDE Plasma System Settings joystick module (`kcm_joystick`).
- Documents how users view joystick state and run calibration (UI help content, not executable logic).

**Important symbols / configuration**
- XML/DocBook prolog uses KDE DocBook DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
- Entities:
- `% addindex "IGNORE"`
- `% Slovenian "INCLUDE"`
- Root metadata:
- `<article id="joystick" lang="&language;">`
- `<date>09.04.2015</date>`
- `<releaseinfo>Plasma 5.3</releaseinfo>`
- Main section id: `<sect1 id="kcm_joystick">`.
- UI labels documented (localized): `Naprava`, `Položaj`, `Gumbi`, `Osi`, `Umeri`; button mentions include `Pokaži sled`, `Kalibriraj`; pressed state shown as `PRESSED`.
- Screenshot assets referenced:
- `joystick-main.png`
- `joystick-calibration.png`

**Dependencies**
- KDE documentation toolchain that resolves DocBook + KDE DTD/entities.
- Shared language/entity setup providing `&language;`.
- Presence of referenced PNG assets in the expected docs media path.
- Upstream KCM UI strings/concepts staying aligned with this translation.

**Integration role**
- Part of localized end-user help for Plasma Desktop’s joystick control module.
- Bridges runtime UI behavior (device selection, axis/button display, calibration workflow) to Slovenian documentation shown in KDE help/manual context.

**Risks**
- Staleness risk: content targets Plasma 5.3; UI/behavior may have changed in later Plasma versions.
- Localization drift: translated labels may diverge from current actual Slovenian UI strings.
- Asset/link risk: missing or moved screenshot files breaks rendered docs.
- Minor terminology inconsistency risk (`Umeri` vs `Kalibriraj`) could confuse if UI text differs.

**Study notes**
- This file is descriptive documentation only; no calibration algorithm or input-handling code is present.
- Useful anchor points for cross-checking with source/UI are `kcm_joystick` section id and listed labels/buttons.
- If auditing localization quality, verify label parity against current KCM `.po` strings and screenshot currency.

