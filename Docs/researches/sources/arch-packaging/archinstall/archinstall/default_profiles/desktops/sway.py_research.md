# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/sway.py

## Purpose
Defines `SwayProfile`, a Wayland window-manager profile with configurable seat backend and comprehensive companion packages.

## Important symbols/config
- `SwayProfile(Profile)` with:
- Name: `Sway`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `custom_settings` initializes `CustomSetting.SeatAccess`.
- `packages`: `sway`, `swaybg`, `swaylock`, `swayidle`, `waybar`, `wmenu`, `brightnessctl`, `grim`, `slurp`, `pavucontrol`, `foot`, `xorg-xwayland`, plus selected seat backend package.
- `default_greeter_type`: `GreeterType.Lightdm`.
- `services`: enables selected seat backend service.
- `do_on_select`: async seat backend selection.

## Dependencies
- Uses `select_seat_access` from `desktops.utils`.
- Uses profile framework enums/custom setting support.

## Integration role
- Central Wayland WM preset with explicit choice of seat-management strategy.
- Connects TUI selection to install-time package list and service activation.

## Risks
- Behavior depends on correct seat backend choice for host environment.
- Dynamic package/service state can be harder to test than static profiles.

## Study notes
- Pattern closely mirrors `niri.py` and `labwc.py`, enabling shared maintenance strategies.
