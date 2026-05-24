# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012248-fda185a99bed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
Russian DocBook user documentation for KDE Plasma’s System Settings module `solid-device-automounter` (“Внешние носители информации”). It explains how automatic mounting of removable storage works, including global toggles and per-device overrides.

### Important symbols and configuration surfaced
- Doc metadata and scope:
  - `article id="solid-device-automounter"`
  - `lang="&language;"` with Russian entity include
  - Release target: `&plasma; 5.20`
  - Date: `08 апреля 2021 г.`
- Core UI options documented:
  - Enable/disable automount globally (`Включить автоматическое монтирование...`)
  - Automount only previously manually mounted devices
  - Mount all removable media at login
  - Automount on device connection
- Per-device policy area:
  - “Особые настройки для носителей информации” / “Автоматическое монтирование”
  - Device-level flags (“Монтировать при входе в систему”, “Монтировать при подключении”) can apply even if corresponding global “all devices” options are off, but still depend on global master enable.
- State reset action:
  - `Забыть о носителе информации` clears remembered-device history relevant to “only previously mounted” behavior.

### Dependencies
- KDE DocBook toolchain:
  - DTD: `kdedbx45.dtd`
  - Entities/macros such as `&plasma;`, `&systemsettings;`, `&USB;`, `&language;`
- Plasma/Solid automounter behavior is referenced conceptually; no implementation code in this file.

### Integration role
- Part of `po/ru` localized documentation for Plasma Desktop.
- Bridges product behavior and Russian-speaking end users, likely consumed by KDE help tooling and packaged docs.
- Encodes UX semantics that should stay aligned with actual System Settings UI and backend automount logic.

### Risks
- Translation/behavior drift risk: wording may become inaccurate as Plasma UI labels or automount logic evolve beyond 5.20.
- Potential ambiguity for users around precedence rules (global master switch vs per-device settings) if implementation changes.
- Terminology consistency risk across Russian KDE docs (e.g., “внешние носители”, “подключаемые устройства”, “точки входа”).

### Study notes
- This is documentation-only, not executable config.
- Precedence model captured in text:
  - Global master enable is authoritative.
  - Per-device settings refine behavior.
  - “Remembered device” state affects selective automount mode.
- Includes explicit translator and reviewer credits, useful for provenance in localization audits.

