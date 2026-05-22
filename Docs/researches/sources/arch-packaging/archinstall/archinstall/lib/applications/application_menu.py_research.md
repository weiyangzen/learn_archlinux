# Research: `sources/arch-packaging/archinstall/archinstall/lib/applications/application_menu.py`

## Purpose
Defines TUI workflow for collecting `ApplicationConfiguration` choices. It contains `ApplicationMenu` plus async selector helpers for Bluetooth, audio, print service, power management, firewall, and optional font packages.

## Important Symbols / Config
- `ApplicationMenu(AbstractSubMenu[ApplicationConfiguration])`:
  - Initializes from optional preset, else new `ApplicationConfiguration()`.
  - Builds menu items in `_define_menu_options()` with checkmarks enabled.
  - `show()` returns updated `_app_config` after parent submenu execution.
- Menu items (`key` fields map directly into config fields):
  - `bluetooth_config`, `audio_config`, `print_service_config`, `power_management_config`, `firewall_config`, `fonts_config`.
- Hardware-aware gating:
  - Power management item `enabled=SysInfo.has_battery()`.
- Preview helpers:
  - `_prev_bluetooth`, `_prev_audio`, `_prev_print_service`, `_prev_power_management`, `_prev_firewall`, `_prev_fonts` format summary text with `tr(...)` localization.
- Async selector functions:
  - `select_power_management(...)` via enum selection with skip/reset support.
  - `select_bluetooth(...)` and `select_print_service(...)` via boolean confirmation.
  - `select_audio(...)` via explicit item list from `Audio` enum.
  - `select_firewall(...)` via enum selection with reset-to-None behavior.
  - `select_fonts(...)` supports multiselect using `FontPackage` values and descriptions.

## Dependencies
- TUI framework:
  - `AbstractSubMenu`, `MenuItem`, `MenuItemGroup`, `Selection`, `Confirmation`, `ResultType`.
- Hardware and i18n:
  - `SysInfo.has_battery()` and `tr(...)` translation helper.
- Application models/enums:
  - `ApplicationConfiguration`, `Audio*`, `BluetoothConfiguration`, `Firewall*`, `FontPackage`, `FontsConfiguration`, `PowerManagement*`, `PrintServiceConfiguration`.
- Python typing:
  - `override` decorator for interface intent.

## Integration Role
- Primary user-facing configuration collection layer before install execution.
- Produces the config contract consumed by `ApplicationHandler.install_applications(...)`.
- Encodes UX semantics for skip vs reset:
  - Skip usually preserves preset.
  - Reset typically clears section (`None`) where supported.

## Risks
- `select_audio` raises `ValueError` on `ResultType.Reset`; unlike other selectors, reset is not gracefully mapped, so future UI behavior changes could trigger runtime errors.
- `select_print_service` calls `result.get_value()` twice in selection branch; harmless but redundant and easy to miss in maintenance.
- Behavior consistency depends on matching `ResultType` handling across selectors; divergence can cause subtle preset/reset regressions.

## Study Notes
- The module cleanly separates menu rendering (`ApplicationMenu`) from per-feature selection functions.
- `fonts` preview concatenates selected package enum values; empty selection resolves to `None` in selector, intentionally disabling font install.
- Localization coverage is broad for display strings, useful when auditing UX for i18n completeness.
