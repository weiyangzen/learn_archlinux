# Research: `sources/arch-packaging/archinstall/archinstall/lib/general/system_menu.py`

## Purpose
Implements async TUI selection for system-level install decisions: kernel set, unified kernel image usage, GPU driver profile, and zram swap configuration.

## Important Symbols / Config
- `select_kernel(preset: list[Kernel]=[]) -> list[Kernel]`:
  - Multi-select kernel chooser from `Kernel` enum.
  - Default/focus set to `DEFAULT_KERNEL`.
  - `Reset` clears to empty list.
- `select_uki(preset: bool=True) -> bool`:
  - Confirmation for unified kernel images.
- `select_driver(options: list[GfxDriver]=[], preset: GfxDriver|None=None) -> GfxDriver|None`:
  - If options omitted, uses all `GfxDriver` values.
  - Per-item preview shows package set via `packages_text()`.
  - Header adds hardware-specific guidance using `SysInfo` GPU detection methods.
  - `Reset` maps to `None`.
- `select_swap(preset: ZramConfiguration=ZramConfiguration(enabled=True)) -> ZramConfiguration`:
  - First confirms zram swap enablement.
  - If enabled, follows with algorithm selection from `ZramAlgorithm`.
  - Default algorithm focus is `preset.algorithm`; default value is `ZSTD`.
  - Uses `assert_never` in nested result-type match for strict typing intent.

## Dependencies
- Hardware/domain models:
  - `GfxDriver`, `SysInfo`
  - `Kernel`, `DEFAULT_KERNEL`
  - `ZramAlgorithm`, `ZramConfiguration`
- Translation:
  - `tr`
- TUI stack:
  - `Confirmation`, `Selection`
  - `MenuItem`, `MenuItemGroup`
  - `ResultType`
- Typing utility:
  - `assert_never`

## Integration Role
Centralizes system installation choices and converts TUI interactions into structured domain objects consumed by downstream install planning/execution.

## Risks
- Mutable default arguments:
  - `preset: list[Kernel]=[]`
  - `options: list[GfxDriver]=[]`
  - `preset: ZramConfiguration=ZramConfiguration(enabled=True)`
  These can cause shared-state surprises if mutated over time.
- `select_swap` creates `group = MenuItemGroup.yes_no()` but does not pass `group` to `Confirmation`; this may indicate dead code or API mismatch.
- Unhandled `ResultType` branches in some top-level matches can become runtime exceptions if TUI behavior expands.

## Study Notes
- Driver selection is context-aware (hardware hints + package preview), making it one of the richer UX flows in this module.
- Nested prompt pattern in `select_swap` demonstrates conditional follow-up configuration pathing.
