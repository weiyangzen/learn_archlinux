# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktop.py

## Purpose
Defines `DesktopProfile`, the top-level desktop selection profile. It orchestrates selection of desktop subprofiles, installs shared desktop utilities, delegates install/provision hooks, and conditionally ensures Xorg base packages are installed.

## Important symbols/config
- `DesktopProfile(Profile)`
- `__init__(current_selection=[])`: marks profile as `ProfileType.Desktop` and enables greeter support.
- `packages` property: shared desktop package list (`nano`, `vim`, `openssh`, `htop`, `wget`, `smartmontools`, `xdg-utils`).
- `default_greeter_type`: computes first available greeter from selected desktop subprofiles.
- `_do_on_select_profiles()`: invokes `do_on_select()` on each selected subprofile.
- `do_on_select()`: builds TUI multi-select menu from `profile_handler.get_desktop_profiles()`.
- `install()`: installs shared packages, enables services from each subprofile, adds `xorg-server/xorg-xinit` once when any selected profile uses `DisplayServerType.Xorg`, then calls subprofile `install()`.

## Dependencies
- Internal models/enums: `Profile`, `ProfileType`, `DisplayServerType`, `GreeterType`, `SelectResult`.
- UI flow: `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Registry: `profile_handler.get_desktop_profiles()`.
- Runtime integration: `Installer`, `User`, and logging via `info`.

## Integration role
- Acts as aggregator between profile registry, TUI profile selection, and installer execution.
- Bridges top-level “Desktop” choice into concrete desktop environment/window manager profiles.

## Risks
- Mutable default argument (`current_selection: list[Self] = []`) can leak state across instances.
- `default_greeter_type` chooses the first dict key, not a deterministic conflict-resolution strategy.
- `ResultType` match has no explicit fallback branch; unexpected types could produce implicit `None` returns.
- Xorg package installation logic is duplicated conceptually with `XorgProfile` behavior in other flows.

## Study notes
- Uses Python `typing.override` annotations for method/property overrides.
- Selection supports reset/skip and preview text rendering from each candidate profile.
- Service enablement is centralized here rather than in every desktop subprofile.
