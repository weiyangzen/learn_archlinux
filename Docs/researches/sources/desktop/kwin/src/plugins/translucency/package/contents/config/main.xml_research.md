# Research: sources/desktop/kwin/src/plugins/translucency/package/contents/config/main.xml

Source group: `group-011417-718f81046ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/translucency/package/contents/config/main.xml`

### Purpose
Defines the translucency plugin’s persisted configuration schema using KDE’s `kcfg` format. It declares user-tunable settings (with defaults) that KWin/KCM code can load/save consistently.

### Important Symbols / Configuration
- Root: `<kcfg ...>` with KDE `kcfg` namespace and schema.
- `<kcfgfile name=""/>`: config file target is left empty here (likely resolved by surrounding plugin/KConfig setup).
- Single unnamed `<group name="">` containing entries:
  - `MoveResize` (`Int`, default `80`)
  - `Dialogs` (`UInt`, default `100`)
  - `Inactive` (`UInt`, default `100`)
  - `ComboboxPopups` (`UInt`, default `100`)
  - `Menus` (`UInt`, default `100`)
  - `ExcludeFullScreen` (`Bool`, default `false`)
  - `IndividualMenuConfig` (`Bool`, default `false`)
  - `DropdownMenus` (`UInt`, default `100`)
  - `PopupMenus` (`UInt`, default `100`)
  - `TornOffMenus` (`UInt`, default `100`)

These names suggest opacity/translucency levels by window/menu category, where `100` likely means fully opaque and lower values increase translucency.

### Dependencies
- KDE KConfigXT (`kcfg`) tooling and runtime consumers.
- XML schema at `http://www.kde.org/standards/kcfg/1.0/kcfg.xsd`.
- Downstream code/UI that references these exact keys and types.

### Integration Role
Acts as the contract between:
1. Config UI (sliders/checkboxes),
2. Stored settings backend,
3. Translucency effect logic in KWin.

Type/name/default mismatches here would directly affect generated config accessors and runtime behavior.

### Risks
- Empty group/file names can be fragile if assumptions in consuming code change.
- `UInt`/`Int` choice is inconsistent (`MoveResize` is signed, others unsigned) and could matter for validation or generated API.
- No explicit bounds in schema; out-of-range values must be handled elsewhere.
- Key renames/removals would break compatibility with existing user configs unless migration exists.

### Study Notes
- Verify where generated config class is consumed and whether values are clamped (e.g., 0–100).
- Check how `Menus` interacts with `IndividualMenuConfig` + specific menu entries (`DropdownMenus`, `PopupMenus`, `TornOffMenus`) to confirm precedence.
- Confirm actual target config file/group resolution since both are empty in this schema.

