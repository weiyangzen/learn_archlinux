# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/joystick/index.docbook

Source group: `group-012362-153066ec4cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/joystick/index.docbook`

### Purpose
Ukrainian DocBook documentation page for KDE System Settings joystick module (`kcm_joystick`), explaining device selection, live input visualization, button/axis status, and calibration workflow.

### Important symbols / configuration
- Root metadata:
  - `<article id="joystick" lang="&language;">`
  - DocBook 4.5 KDE variant DTD: `dtd/kdedbx45.dtd`
  - Entities: `% addindex "IGNORE"`, `% Ukrainian "INCLUDE"`
- Versioning/content metadata:
  - `<date>9 квітня 2015 року</date>`
  - `<releaseinfo>Плазма 5.3</releaseinfo>`
- Main functional section:
  - `<sect1 id="kcm_joystick">` (calibration section)
- UI labels documented:
  - `Пристрій`, `Позиція`, `Кнопки`, `Осі`, `Відкалібрувати`
  - Behavioral label: `НАТИСНУТО`
  - Action control: `Показувати слід`
- Media references:
  - `joystick-main.png`
  - `joystick-calibration.png`

### Dependencies
- KDE DocBook toolchain expecting KDE-specific DTD and entity handling.
- Shared localization/entity setup providing `&language;`.
- Screenshot assets must exist at referenced relative paths.
- Terminology consistency with other Ukrainian KDE docs/translations.

### Integration role
Acts as localized end-user help content for Plasma’s joystick KCM. It bridges raw joystick diagnostics/calibration UI to user-facing guidance in Ukrainian and is likely packaged into KDE help/documentation artifacts.

### Risks
- Staleness risk: content tied to Plasma 5.3 (2015), UI labels/flow may have drifted.
- Build fragility if DTD/entity resolution or image assets are missing.
- Translation drift risk if module UI strings changed but docs did not.
- Guidance assumes traditional joystick device-path handling; modern input stack differences may reduce accuracy.

### Study notes
- Compare against current upstream English joystick KCM doc for behavioral/UI deltas.
- Verify whether `kcm_joystick` still exposes identical controls (`trace`, per-axis calibration flow).
- Check localization QA for Ukrainian terminology consistency (`контролер/джойстик/ігровий пульт`).
- Confirm screenshot assets match current UI or mark as historical if intentionally legacy.

