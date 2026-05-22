# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/mate.py

## Purpose
Defines `MateProfile`, an Xorg desktop environment profile for MATE.

## Important symbols/config
- `MateProfile(Profile)` with:
- Name: `Mate`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `mate`, `mate-extra`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Imports profile framework symbols only.

## Integration role
- Exposes MATE selection with a concise meta-package strategy.
- Delegates most desktop composition to Arch package groups/meta packages.

## Risks
- Very high reliance on transitive package definitions of `mate`/`mate-extra`.
- No custom hooks for configuration or service adjustments.

## Study notes
- Minimal, declarative profile suitable for baseline DE behavior.
