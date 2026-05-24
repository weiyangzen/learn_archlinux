# Research: sources/desktop/kwin/src/plugins/videowall/package/contents/ui/config.ui

Source group: `group-011423-698d8f71a481`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/videowall/package/contents/ui/config.ui`

### Purpose
Qt Designer `.ui` form for the KWin Video Wall plugin’s configuration panel. It exposes two filter controls:
- `Apply to` (whitelist behavior)
- `Ignore` (blacklist behavior)

The UI is designed to switch between editable text fields and summary labels (`All` / `None`) based on checkbox state.

### Important Symbols / Configuration
- Root class/widget: `KWin::VideoWallConfigForm` (`QWidget`)
- Layout: `QFormLayout` with two rows.
- Config-bound widgets (via `kcfg_` naming convention):
  - `kcfg_ApplyTo` (`QCheckBox`, default checked `true`)
  - `kcfg_Whitelist` (`QLineEdit`, default text: `vlc, xv, vdpau, smplayer, dragon, xine, ffplay`)
  - `kcfg_Ignore` (`QCheckBox`, default unchecked)
  - `kcfg_Blacklist` (`QLineEdit`, initially hidden)
- Status labels:
  - `applyLabel` (`All`, initially hidden)
  - `ignoreLabel` (`None`, initially visible)

### Behavior Wiring (Qt signal/slot)
- `kcfg_ApplyTo.toggled(bool)`:
  - `kcfg_Whitelist.setVisible(bool)`
  - `applyLabel.setHidden(bool)`  
  Effect: checked => show whitelist editor; unchecked => show `All`.
- `kcfg_Ignore.toggled(bool)`:
  - `kcfg_Blacklist.setVisible(bool)`
  - `ignoreLabel.setHidden(bool)`  
  Effect: checked => show blacklist editor; unchecked => show `None`.

### Dependencies
- Qt Widgets (`QWidget`, `QFormLayout`, `QHBoxLayout`, `QCheckBox`, `QLineEdit`, `QLabel`)
- KDE/KConfig binding conventions likely rely on `kcfg_*` object names for automatic config mapping in surrounding KCM/plugin code.

### Integration Role
This file is the declarative UI layer for plugin settings. Runtime logic/config persistence is expected elsewhere (likely KCM/plugin backend), while this form handles:
- user input for class lists
- visual state transitions for enabled/disabled filtering modes

### Risks / Caveats
- No input validation in UI (comma parsing, whitespace normalization, duplicates, invalid class names handled elsewhere or not at all).
- Hardcoded default whitelist may age poorly (new players/compositors not covered).
- UX ambiguity possible: `Apply to` unchecked means “all windows,” but depends on user understanding of `All` label.
- String values are user-facing and should be i18n-reviewed in broader context.

### Study Notes
- Confirm downstream parser semantics for `kcfg_Whitelist`/`kcfg_Blacklist` (case sensitivity, delimiter handling).
- Verify whether unchecked `Apply to` truly bypasses whitelist in effect engine.
- Check if defaults are defined redundantly in both UI and config schema; resolve source-of-truth if duplicated.

