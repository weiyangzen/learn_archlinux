# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/river.py

## Purpose
Defines `RiverProfile`, a Wayland window-manager profile for River.

## Important symbols/config
- `RiverProfile(Profile)` with:
- Name: `River`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `packages`: `foot`, `xdg-desktop-portal-wlr`, `river`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Imports common profile base/enums.

## Integration role
- Adds River WM preset with terminal and wlroots portal support.
- Fits into generic greeter/service handling via LightDM default.

## Risks
- No seat-access selection unlike other Wayland WMs; may rely on external defaults.
- Limited package scope may omit expected ecosystem tools (launcher, bar, lock).

## Study notes
- Minimal wlroots-oriented profile, useful contrast with Sway/Niri complexity.
