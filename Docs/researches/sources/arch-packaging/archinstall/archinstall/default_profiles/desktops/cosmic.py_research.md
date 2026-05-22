# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cosmic.py

## Purpose
Defines `CosmicProfile`, a Wayland desktop environment profile for COSMIC.

## Important symbols/config
- `CosmicProfile(Profile)` with:
- Name: `Cosmic`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `packages`: `cosmic`, `xdg-user-dirs`.
- `default_greeter_type`: `GreeterType.CosmicSession`.

## Dependencies
- Relies on profile framework enums/base class.

## Integration role
- Adds COSMIC as a first-class desktop choice.
- Signals installer to use COSMIC-specific session greeter type.

## Risks
- Minimal package list may rely heavily on transitive dependencies.
- Emerging desktop stack can change package boundaries quickly.

## Study notes
- Leanest DE profile in this set; useful baseline for comparing packaging philosophy.
