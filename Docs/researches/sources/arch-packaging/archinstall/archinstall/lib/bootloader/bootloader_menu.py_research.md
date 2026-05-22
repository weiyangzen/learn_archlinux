# Research: sources/arch-packaging/archinstall/archinstall/lib/bootloader/bootloader_menu.py

## Purpose
Implements the interactive bootloader configuration UI for `archinstall` TUI flows. It presents bootloader choice, Unified Kernel Image (UKI) toggle, and removable-media install toggle, while dynamically enabling/disabling options based on firmware mode and selected bootloader capabilities.

## Important Symbols / Config
- `class BootloaderMenu(AbstractSubMenu[BootloaderConfiguration])`
- `BootloaderMenu.__init__(bootloader_conf, uefi, skip_boot=False)`
- `_define_menu_options()`
  - Builds three `MenuItem`s with keys: `bootloader`, `uki`, `removable`.
  - Disables `uki` / `removable` and forces corresponding config to `False` when unsupported.
- Preview functions:
  - `_prev_bootloader(item)`
  - `_prev_uki(item)`
  - `_prev_removable(item)`
- Selection handlers:
  - `_select_bootloader(preset)` updates dependent options after a new bootloader is chosen.
  - `_select_uki(preset)` and `_select_removable(preset)` prompt via `Confirmation` and map `ResultType`.
- `show()` override returns mutated `BootloaderConfiguration`.
- `async def select_bootloader(preset, uefi, skip_boot=False)`
  - Builds selectable enum options.
  - Uses `Bootloader.get_default(uefi, skip_boot)` for default focus.

## Dependencies
- Internal menu framework:
  - `archinstall.lib.menu.abstract_menu.AbstractSubMenu`
  - `archinstall.lib.menu.helpers.{Confirmation, Selection}`
  - `archinstall.tui.menu_item.{MenuItem, MenuItemGroup}`
  - `archinstall.tui.result.ResultType`
- Model layer:
  - `archinstall.lib.models.bootloader.{Bootloader, BootloaderConfiguration}`
- Localization:
  - `archinstall.lib.translationhandler.tr`
- Standard library:
  - `textwrap`
  - `typing.override`

## Integration Role
- Acts as the configuration UI adapter between bootloader model capabilities and the generic TUI menu system.
- Enforces capability-aware defaults at interaction time (e.g., disabling UKI/removable when invalid for selected bootloader or non-UEFI mode).
- Provides reusable `select_bootloader(...)` helper for selection flows that may be called outside the class.

## Risks
- `typing.override` requires a Python version that provides it (modern runtime dependency).
- `ResultType.Reset` branches raise `ValueError('Unhandled result type')`; if upstream menu behavior introduces/reset paths here, installation could abort.
- In `_select_bootloader`, when `removable` transitions from disabled to enabled, code auto-sets it to `True`; this implicit state mutation may surprise users or higher-level config expectations.
- `select_bootloader` excludes `Bootloader.NO_BOOTLOADER` unless `skip_boot` is `True`, which tightly couples selection availability to installer-mode assumptions.

## Study Notes
- Capability checks are delegated to enum/model methods (`has_uki_support`, `has_removable_support`, `is_uefi_only` used elsewhere), keeping UI logic thin but highly dependent on model correctness.
- Prompt text for removable install contains strong guidance to keep the option enabled, reflecting a reliability-first installation policy.
- The file is central for user-facing bootloader decisions; policy and UX changes likely belong here first, then in validation logic (`utils.py`).
