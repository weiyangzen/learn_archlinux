# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/labwc.py

## Purpose
Defines `LabwcProfile`, a Wayland window-manager profile with selectable seat-access backend.

## Important symbols/config
- `LabwcProfile(Profile)` with:
- Name: `Labwc`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- Initializes `custom_settings[CustomSetting.SeatAccess]`.
- `packages`: base `alacritty`, `labwc` plus selected seat backend package if set.
- `default_greeter_type`: `GreeterType.Lightdm`.
- `services`: returns selected seat backend as system service.
- `do_on_select`: async selection via `select_seat_access`.

## Dependencies
- Imports `select_seat_access` helper and profile framework symbols.

## Integration role
- Bridges profile selection UI with seat-management infrastructure.
- Dynamically augments package list and service enablement based on user choice.

## Risks
- Dynamic package list depends on string correctness of `custom_settings` value.
- LightDM with Wayland WM may need environment-specific tuning.

## Study notes
- More adaptive than fixed-package WM profiles due to custom setting flow.
