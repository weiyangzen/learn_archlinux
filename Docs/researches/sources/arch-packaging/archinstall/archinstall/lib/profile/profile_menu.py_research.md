# Research: sources/arch-packaging/archinstall/archinstall/lib/profile/profile_menu.py

## Purpose
Defines the interactive TUI submenu for profile configuration (`ProfileMenu`) and helper selection routines (`select_profile`, `select_greeter`). It orchestrates user choices for top-level profile, graphics driver, and greeter with dependency-aware enable/disable behavior.

## Important Symbols / Config
- `class ProfileMenu(AbstractSubMenu[ProfileConfiguration])`
- `_define_menu_options()` builds three keyed menu items:
  - `profile`: profile type selection
  - `gfx_driver`: graphics driver selection, enabled only when selected profile supports drivers
  - `greeter`: greeter selection, enabled with profile gating
- `_select_profile(...)`: updates dependent menu states and defaults when profile changes.
- `_select_gfx_driver(...)`: warns/asks confirmation for unsupported combo (`Sway` + proprietary Nvidia).
- Preview functions:
  - `_prev_gfx`
  - `_prev_greeter`
  - `_preview_profile`
- `select_greeter(...)`: generic greeter picker using `Selection` with skip semantics.
- `select_profile(...)`: top-level profile chooser; executes `do_on_select()` contract and handles:
  - `NewSelection` -> reset other top-level profiles
  - `ResetCurrent` -> reset all top-level profiles and clear selection
  - `SameSelection` -> keep current

## Dependencies
- Profile/domain types:
  - `Profile`, `GreeterType` from `archinstall.default_profiles.profile`
  - `ProfileConfiguration` model
  - `GfxDriver`
- UI framework:
  - `AbstractSubMenu`, `MenuItem`, `MenuItemGroup`
  - `Selection`, `Confirmation`
  - `ResultType`
- Other integration:
  - `select_driver()` from system menu
  - `profile_handler` (imported lazily inside `select_profile`)
  - `tr()` translation wrapper

## Integration Role
- Sits between persisted profile model (`ProfileConfiguration`) and TUI interactions.
- Delegates profile discovery/reset logic to `profile_handler`.
- Produces consistent configuration object consumed later by installation logic (`ProfileHandler.install_profile_config`).

## Risks
- Potential logic inconsistency: greeter menu `enabled` currently mirrors `is_graphic_driver_supported()` instead of `is_greeter_supported()` at menu-definition time, which may permit/disable greeter selection based on the wrong capability.
- Sway/Nvidia check depends on matching `'Sway'` in `current_selection_names()` string set; naming drift could bypass safety prompt.
- `ResultType.Reset` in `select_greeter` is treated as exceptional (`ValueError`), so upstream callers must avoid/reset-proof this path.

## Study Notes
- UI behavior is stateful: selecting a new profile proactively rewrites `gfx_driver`/`greeter` values and enabled flags to prevent stale incompatible settings.
- The module uses async methods throughout to align with TUI event loop behavior.
