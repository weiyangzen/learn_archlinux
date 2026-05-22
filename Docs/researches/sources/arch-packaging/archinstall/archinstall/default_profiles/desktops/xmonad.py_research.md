# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xmonad.py

## Purpose
Defines `XmonadProfile`, an Xorg window-manager profile for XMonad.

## Important symbols/config
- `XmonadProfile(Profile)` with:
- Name: `Xmonad`
- `ProfileType.WindowMgr`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `xmonad`, `xmonad-contrib`, `xmonad-extras`, `xterm`, `dmenu`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Uses shared profile framework classes/enums.

## Integration role
- Adds Haskell-based tiling WM profile with contrib/extras package coverage.
- LightDM default standardizes login manager behavior across many Xorg WMs.

## Risks
- No provisioning of `~/.xmonad` config; user must create/tune manually.
- Runtime behavior can vary based on Haskell toolchain/package consistency.

## Study notes
- Declarative profile primarily focused on package inclusion, with no lifecycle overrides.
