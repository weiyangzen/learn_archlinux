# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012276-2a39b5a304e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
Slovenian (`po/sl`) DocBook help article for KDE Plasma’s **Solid Device Automounter** settings module.  
It explains how global automount options and per-device overrides behave in System Settings.

### Important symbols / configuration surfaced in this file
- Doc identity:
  - `<article id="solid-device-automounter" lang="&language;">`
  - Title: *Samodejna namestitev naprave*.
- Release/document metadata:
  - `<date>08.04.2021</date>`
  - `<releaseinfo>&plasma; 5.20</releaseinfo>`
- DocBook/KDE entities and DTD:
  - `dtd/kdedbx45.dtd`
  - entities like `&plasma;`, `&eg;`, `&USB;`, `&language;`.
- UI option semantics documented (via `<guilabel>` / `<guibutton>`):
  - Master enable: `Omogoči samodejno nameščanje izmenljivih medijev`
  - “Only previously manually mounted devices”
  - “Mount all removable media at login”
  - “Mount on attachment”
  - Per-device override table with `Ob prijavi` / `Ob pritrditvi`
  - `Pozabi napravo` (forget known device memory)

### Dependencies
- KDE DocBook toolchain and KDE DocBook variant DTD.
- Plasma/KCM help integration that resolves KDE entities and renders DocBook.
- Translation/localization pipeline for Slovenian docs.

### Integration role
This is user-facing documentation tied to the automounter KCM. It encodes behavior contracts for:
- precedence of global toggle vs per-device overrides,
- known-device memory model,
- login-time and attach-time automount behavior.

### Risks
- **Behavior drift risk**: docs are pinned to Plasma 5.20; runtime behavior may have changed in newer Plasma.
- **Translation precision risk**: nuanced logic (global override precedence, “remembered” device semantics) can be misunderstood if wording is ambiguous.
- **Minor editorial issues**: visible spacing/wording inconsistencies (example: missing space in `označen,bo`) can reduce clarity.

### Study notes
- Precedence is explicit: disabling global automount nullifies all per-device override effects.
- “Remembered device” means historically mounted for file access, not merely physically connected (e.g., charging-only USB connection does not count).
- `Pozabi napravo` is only operationally relevant when “automount only previously mounted” mode is used.

