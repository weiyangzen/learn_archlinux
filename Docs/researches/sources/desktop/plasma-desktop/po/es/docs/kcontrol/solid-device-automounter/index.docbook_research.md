# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012036-be3144ad1a37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
Spanish DocBook user documentation for KDE Plasma’s **Solid Device Automounter** settings module (`kcontrol`). It explains how global automount behavior and per-device overrides work for removable storage.

### Important Symbols / Configuration
- Doc metadata:
  - `article id="solid-device-automounter"`
  - `lang="&language;"` with `%Spanish` entity include
  - `date`: `2021-04-08`
  - `releaseinfo`: `&plasma; 5.20`
- Key UI options documented (`<guilabel>`/`<guibutton>`):
  - `Activar montaje automático de medios extraíbles` (master enable; hard gate)
  - `Montar automáticamente solo los medios... montados de forma manual` (remembered-devices-only mode)
  - `Montar automáticamente todos ... durante al inicio` (startup automount)
  - `Montar automáticamente todos ... cuando sean insertados` (hotplug automount)
  - Per-device override list (`Montaje automático` table with `Durante el inicio` / `Al insertar`)
  - `Dispositivo olvidado` button (clears remembered device state)

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`
- KDE XML entities/macros such as `&plasma;`, `&USB;`, `&language;`
- Translation/PO documentation tree under `po/es/...` (Spanish locale packaging flow)

### Integration Role
- End-user help content tied to the Plasma System Settings automounter KCM.
- Clarifies precedence model:
  - Global master toggle disables all automount regardless of per-device entries.
  - Per-device startup/insert flags can override corresponding global startup/insert defaults when master toggle is enabled.
- Supports localization for Spanish-speaking users in desktop help systems.

### Risks / Quality Notes
- Translation quality issues visible in text (grammar/wording):
  - “sobre escritura” likely intended as “sobrescritura”
  - “durante al inicio” awkward phrasing
  - “la próxima vez que lo veo” likely typo for “vea”
- Terminology consistency risk between UI labels and documentation strings may confuse users if labels changed in code.
- Version pinning to Plasma 5.20 means potential drift versus newer behavior/UI.

### Study Notes
- This file is descriptive documentation only; no executable logic.
- For behavior verification, cross-check against:
  - Actual KCM UI labels in current Plasma branch
  - Automounter backend state model for “remembered” devices and “forget device” semantics.


