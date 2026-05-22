# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cinnamon.py

## Purpose
Defines `CinnamonProfile`, an Xorg-based Cinnamon desktop environment profile.

## Important symbols/config
- `CinnamonProfile(Profile)` with:
- Name: `Cinnamon`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `cinnamon`, `system-config-printer`, `gnome-keyring`, `gnome-terminal`, `engrampa`, `gnome-screenshot`, `gvfs-smb`, `xed`, `xdg-user-dirs-gtk`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Uses profile base/enums from `archinstall.default_profiles.profile`.

## Integration role
- Adds a full-featured Cinnamon preset including printing, keyring, archive, SMB, and editor utilities.
- Connects to installer greeter selection defaults via LightDM.

## Risks
- Cross-desktop dependency mix (GNOME tools inside Cinnamon) can drift with upstream packaging changes.
- No validation logic around package availability at profile definition level.

## Study notes
- Configuration is package-centric only; no runtime hooks or custom settings.
