# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xfce4.py

## Purpose
Defines `Xfce4Profile`, an Xorg desktop environment profile for XFCE.

## Important symbols/config
- `Xfce4Profile(Profile)` with:
- Name: `Xfce4`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `xfce4`, `xfce4-goodies`, `pavucontrol`, `gvfs`, `xarchiver`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Imports profile framework symbols.

## Integration role
- Supplies XFCE option with common extras and desktop utility packages.
- Integrates with global greeter logic through LightDM default.

## Risks
- Package composition is static and may lag upstream XFCE recommendations.
- No hooks for user config initialization.

## Study notes
- Balanced middle-ground profile: richer than minimal WM presets, simpler than interactive profiles.
