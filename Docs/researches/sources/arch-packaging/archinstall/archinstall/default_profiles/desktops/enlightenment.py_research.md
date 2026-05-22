# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/enlightenment.py

## Purpose
Defines `EnlightenmentProfile`, an Xorg window-manager profile for Enlightenment.

## Important symbols/config
- `EnlightenmentProfile(Profile)` with:
- Name: `Enlightenment`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `enlightenment`, `terminology`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Uses shared profile framework types.

## Integration role
- Provides lightweight WM-style option with Enlightenment ecosystem terminal.
- Uses LightDM as login manager default for session launch.

## Risks
- Very minimal package set; missing companion utilities may affect first-run expectations.
- No post-install adaptation for user config.

## Study notes
- One of the smallest WM profiles; easy to audit and extend.
