# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/niri.py

## Purpose
Defines `NiriProfile`, a Wayland window-manager profile with interactive seat-access selection and broader companion tooling.

## Important symbols/config
- `NiriProfile(Profile)` with:
- Name: `Niri`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- Initializes `custom_settings` for `CustomSetting.SeatAccess`.
- `packages`: `niri`, `alacritty`, `fuzzel`, `mako`, `xorg-xwayland`, `waybar`, `swaybg`, `swayidle`, `swaylock`, `xdg-desktop-portal-gnome`, plus selected seat package.
- `default_greeter_type`: `GreeterType.Lightdm`.
- `services`: returns selected seat backend service.
- `do_on_select`: async seat backend selection.

## Dependencies
- Depends on `select_seat_access` helper and profile framework types.

## Integration role
- Integrates user-driven seat backend into both package and service layers.
- Reuses Sway ecosystem utilities for a complete Niri session scaffold.

## Risks
- Portal choice (`xdg-desktop-portal-gnome`) may not be optimal in all Niri setups.
- Backend selection persistence assumes stable custom-setting key/value mapping.

## Study notes
- Shows pragmatic cross-compositor package reuse rather than strict compositor-specific stack.
