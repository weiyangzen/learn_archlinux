# Research: sources/input/fcitx5/src/CMakeLists.txt

Source group: `group-022557-cb669ada9ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/CMakeLists.txt`

### Purpose
Top-level build orchestration for `src/` in fcitx5: defines a global compile definition and wires major subcomponents (`lib`, `modules`, `frontend`, `im`, `ui`, optional `server`, and `tools`).

### Important symbols / configuration
- `add_definitions("-DFCITX_GETTEXT_DOMAIN=\"fcitx5\"")`
  - Injects `FCITX_GETTEXT_DOMAIN=fcitx5` as a compile definition for translation domain usage.
- `ENABLE_SERVER`
  - Gates inclusion of `server` build subtree.
- `BUILD_SHARED_FCITX_ADDON`
  - Controls addon linkage model; when `OFF`, static addon import path is activated.
- `fcitx5_get_addon_targets(ADDON_TARGETS modules frontend im ui)`
  - Collects addon targets from listed subdirs.
- `fcitx5_import_addons(...)`
  - Imports collected addons into target `fcitx5` via registry function variable `getStaticAddon`.

### Dependencies
- Structural dependency on subdirectories:
  - Always: `lib`, `modules`, `frontend`, `im`, `ui`, `tools`
  - Conditional: `server`
- Functional dependency on custom CMake macros/functions:
  - `fcitx5_get_addon_targets`
  - `fcitx5_import_addons`
- Implied target dependency: main `fcitx5` target must exist/align with static addon import expectations.

### Integration role
Acts as the central composition layer for runtime architecture:
- Core libraries + addon ecosystems are always built.
- Server runtime is feature-flagged.
- Static builds consolidate addons into the main binary through explicit registry wiring.

### Risks
- Global `add_definitions` is broad-scoped and can unintentionally affect all downstream targets.
- Static addon import path is only executed under specific flag combinations; mis-set flags can cause missing addon registration behavior.
- Hardcoded addon source groups (`modules frontend im ui`) require maintenance when component layout changes.

### Study notes
- Trace where `ENABLE_SERVER` and `BUILD_SHARED_FCITX_ADDON` are defined/defaulted to understand build matrix behavior.
- Locate definitions of `fcitx5_get_addon_targets` / `fcitx5_import_addons` to confirm generated symbols and registration flow.
- Compare runtime plugin discovery behavior between shared-addon and static-addon modes.

