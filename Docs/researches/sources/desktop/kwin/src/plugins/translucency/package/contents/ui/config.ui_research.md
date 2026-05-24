# Research: sources/desktop/kwin/src/plugins/translucency/package/contents/ui/config.ui

Source group: `group-011418-f41a5c9df4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/translucency/package/contents/ui/config.ui`

### Purpose
Qt Designer `.ui` form defining the configuration panel for KWin’s translucency effect. It exposes user-facing controls for opacity/transparency behavior across window types and menu categories.

### Important Symbols / Configuration
- Root form class/widget: `KWin::TranslucencyEffectConfigForm` (`QWidget`), window title `Translucency`.
- Main groups:
  - `m_opacityGroupBox`: “General Translucency Settings”
  - `kcfg_IndividualMenuConfig` (`QGroupBox`, checkable): “Set menu translucency independently”
- KConfig-bound controls (by `kcfg_*` naming):
  - Sliders: `kcfg_Inactive`, `kcfg_MoveResize`, `kcfg_Dialogs`, `kcfg_ComboboxPopups`, `kcfg_Menus`
  - Independent menu sliders: `kcfg_DropdownMenus`, `kcfg_PopupMenus`, `kcfg_TornOffMenus`
  - Checkbox: `kcfg_ExcludeFullScreen` (default unchecked)
  - Group toggle default: `kcfg_IndividualMenuConfig` unchecked
- Slider ranges are consistent: `minimum=10`, `maximum=100`, `tickInterval=10`, horizontal, ticks below.
- Labels include buddy links to controls for keyboard/accessibility.
- Explicit tab order includes all major controls.

### Dependencies
- Qt Widgets/UI XML schema (`ui version="4.0"`), including `QGroupBox`, `QSlider`, `QCheckBox`, `QLabel`, layouts/spacers.
- KWin/KConfig integration convention via `kcfg_*` object names (expected to map to config keys in companion config metadata/code).

### Integration Role
- Serves as the declarative UI for effect settings likely loaded by a KCM/config module.
- Encodes one behavioral rule via signal-slot connection:
  - `kcfg_IndividualMenuConfig.toggled(bool)` -> `kcfg_Menus.setDisabled(bool)`
  - Effect: enabling independent menu config disables the global `Menus` slider to avoid conflicting inputs.

### Risks / Constraints
- Range floor at `10` prevents fully transparent (`0`) values; intentional but limits edge-case tuning.
- UI text implies transparency continuum but does not show numeric value labels; users may lack precision feedback.
- Behavioral coupling only disables `kcfg_Menus`; assumes backend correctly prioritizes individual menu values when enabled.
- Default `Exclude fullscreen windows=false` may surprise users if fullscreen translucency causes readability/perf issues.

### Study Notes
- This file is purely presentation + one UI-level interaction; policy/actual opacity application is elsewhere.
- Verify corresponding config schema/defaults in related KWin translucency plugin files to confirm key names and precedence logic.
- Useful audit points: localization strings, accessibility (keyboard focus + buddies are present), and whether disabled-state semantics match runtime behavior.

