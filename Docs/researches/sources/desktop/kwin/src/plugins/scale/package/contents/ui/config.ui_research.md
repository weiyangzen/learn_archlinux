# Research: sources/desktop/kwin/src/plugins/scale/package/contents/ui/config.ui

Source group: `group-011376-d378c03d6924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/scale/package/contents/ui/config.ui`

### Purpose
Qt Designer `.ui` form for the KWin Scale effect configuration panel. It defines user-editable parameters for animation timing and window open/close scaling.

### Important symbols / configuration
- Root widget/class: `QWidget` / `ScaleEffectConfig`.
- Layout: `QFormLayout` (`formLayout`) with label+field rows.
- Config-bound fields (notable `kcfg_` prefix):
  - `kcfg_Duration` (`QSpinBox`)
    - `specialValueText`: `"Default"`
    - `suffix`: `" milliseconds"`
    - `maximum`: `9999`
    - `singleStep`: `5`
  - `kcfg_InScale` (`QDoubleSpinBox`)
    - `maximum`: `9.99`
    - `singleStep`: `0.05`
  - `kcfg_OutScale` (`QDoubleSpinBox`)
    - `maximum`: `9.99`
    - `singleStep`: `0.05`
- Labels:
  - `Duration:`
  - `Window open scale:`
  - `Window close scale:`

### Dependencies
- Qt Widgets UI schema (`<ui version="4.0">`), using `QFormLayout`, `QLabel`, `QSpinBox`, `QDoubleSpinBox`.
- Implicit KDE/KConfig integration convention via `kcfg_*` object names (typically auto-bound to config keys by KConfigXT-driven config modules).

### Integration role
Acts as the declarative UI layer for the Scale effect settings page in KWin plugin packaging (`package/contents/ui`). Runtime code (outside this file) is expected to load this form and map `kcfg_*` widgets to persisted effect settings.

### Risks / limitations
- No minimum values explicitly set; effective lower bounds rely on widget defaults or external config schema validation.
- “Default” handling for `kcfg_Duration` depends on matching backend semantics (usually special value at min); mismatch risk if backend expects different sentinel behavior.
- UI text is static here; localization depends on external extraction/translation tooling.

### Study notes
- Verify corresponding config schema/key definitions for `Duration`, `InScale`, `OutScale` to confirm ranges/default semantics.
- Check loader/controller code to confirm how `specialValueText` is interpreted and whether zero/min maps to “use global/default animation duration.”

