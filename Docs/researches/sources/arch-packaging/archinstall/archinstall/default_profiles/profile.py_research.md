# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/profile.py

## Purpose
Core profile abstraction and enum definitions for the default profile framework. It provides shared metadata, selection state, capability checks, and extensibility hooks used by all concrete profiles.

## Important symbols/config
- Enums:
  - `DisplayServerType`: `Xorg`, `Wayland`.
  - `ProfileType`: top-level and detailed categories (`Server`, `Desktop`, `Xorg`, `Minimal`, `Custom`, `ServerType`, `WindowMgr`, `DesktopEnv`, `CustomType`, `Application`).
  - `GreeterType`: known display manager/greeter package identifiers.
  - `SelectResult`: `NewSelection`, `SameSelection`, `ResetCurrent`.
  - `CustomSetting(StrEnum)`: `SeatAccess`, `PlasmaFlavor`.
- `Profile` base class:
  - Constructor stores identity, type, selection state, packages/services, capability flags (`support_gfx_driver`, `support_greeter`), and display server.
  - Hook methods: `install()`, `post_install()`, `provision()`, `do_on_select()`, `set_custom_settings()`, `json()`.
  - Classification helpers: `is_top_level_profile()`, `is_desktop_profile()`, `is_server_type_profile()`, etc.
  - Capability helpers: `is_graphic_driver_supported()`, `is_greeter_supported()`.
  - Text helpers: `preview_text()` and `packages_text(include_sub_packages=False)` using translation wrapper `tr`.

## Dependencies
- Python stdlib: `Enum`, `StrEnum`, `auto`, typing (`Self`, `TYPE_CHECKING`).
- i18n: `archinstall.lib.translationhandler.tr`.
- Type-only integration points: `Installer`, `User`.

## Integration role
- Central contract used by all profile implementations and profile-selection UI flows.
- Encapsulates per-profile package/service data and execution hooks consumed by installer orchestration.

## Risks
- Multiple mutable default arguments (`current_selection=[]`, `packages=[]`, `services=[]`) can cause cross-instance state bleed.
- `is_graphic_driver_supported()` uses direct access to protected member (`p._support_gfx_driver`) of child profiles; tightly coupled internals.
- Base hook methods are mostly no-op and rely on subclasses to implement critical behavior; missing overrides can silently do nothing.
- `packages_text()` always emits an "Installed packages" header, including when package set is empty.

## Study notes
- `custom_enabled` exists for custom profiles but is not exercised here.
- `preview_text()` changes behavior based on profile type and display server metadata.
- The module is the most important extension point for adding new default profile classes.
