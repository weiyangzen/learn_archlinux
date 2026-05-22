# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/qtile.py

## Purpose
Defines `QtileProfile`, an Xorg window-manager profile for Qtile.

## Important symbols/config
- `QtileProfile(Profile)` with:
- Name: `Qtile`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `qtile`, `alacritty`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Uses shared profile framework imports.

## Integration role
- Provides a minimal Qtile option in profile selection.
- Keeps install footprint small and composable with broader installer choices.

## Risks
- No default launcher/status/lock utilities; first-run experience depends on user customization.
- No post-install config scaffolding.

## Study notes
- One of the simplest WM definitions; mostly a package alias wrapper.
