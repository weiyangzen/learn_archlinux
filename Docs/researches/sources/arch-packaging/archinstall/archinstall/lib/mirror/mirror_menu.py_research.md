# Research: `sources/arch-packaging/archinstall/archinstall/lib/mirror/mirror_menu.py`

## Purpose
Defines interactive TUI workflows for mirror configuration: selecting mirror regions, adding custom mirror servers, adding custom repositories, and enabling optional Arch repositories.

## Important Symbols / Config
- `CustomMirrorRepositoriesList(ListManager[CustomRepository])`
  - Actions: add/change/delete custom repository.
  - `_add_custom_repository()` gathers `name`, `url`, `SignCheck`, `SignOption` through stepwise prompts.
- `CustomMirrorServersList(ListManager[CustomServer])`
  - Actions: add/change/delete custom server URL.
- `MirrorMenu(AbstractSubMenu[MirrorConfiguration])`
  - Menu keys: `mirror_regions`, `custom_servers`, `optional_repositories`, `custom_repositories`.
  - Uses preview hooks (`_prev_regions`, `_prev_additional_repos`, `_prev_custom_mirror`, `_prev_custom_servers`).
- Free async functions:
  - `select_mirror_regions()` (loads handler data via `Loading`, multi-select regions)
  - `add_custom_mirror_servers()`
  - `select_custom_mirror()`
  - `select_optional_repositories()` (`Multilib`, `MultilibTesting`, `CoreTesting`, `ExtraTesting`)

## Dependencies
- TUI/menu framework: `AbstractSubMenu`, `ListManager`, `Input`, `Selection`, `Loading`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Mirror/domain models: `MirrorConfiguration`, `MirrorRegion`, `CustomRepository`, `CustomServer`, `SignCheck`, `SignOption`, `Repository`.
- Data source service: `MirrorListHandler` from `mirror_handler.py`.
- Utilities: `tr` (i18n), `as_table` formatter, `typing.override`.

## Integration Role
- Presentation and interaction layer over mirror configuration domain models.
- Bridges user choices into `MirrorConfiguration` fields that installer pipeline can consume later.
- Delegates mirror data loading to `MirrorListHandler` to keep remote/local parsing out of UI code.

## Risks
- Mutable default args (`preset: list[...] = []`) in helper functions can create shared-state bugs if mutated later.
- `_prev_regions()` can produce very large preview text when many URLs are selected.
- Inconsistent fallbacks: some handlers return `preset`, others `None` on unexpected result types.
- `handle_action` replacement behavior is identity-based for delete but name/url-based for update; duplicate semantics may be surprising.

## Study Notes
- Control flow is robustly typed with explicit `match result.type_` in most prompts.
- Menu is checkmark-enabled and reset-capable, matching installer UX patterns.
- Optional repository selection is deliberately constrained to non-default repos; defaults remain elsewhere in system policy.
