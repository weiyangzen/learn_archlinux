# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/deepin.py

## Purpose
Defines `DeepinProfile`, an Xorg-based Deepin desktop environment preset.

## Important symbols/config
- `DeepinProfile(Profile)` with:
- Name: `Deepin`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- `packages`: `deepin`, `deepin-terminal`, `deepin-editor`.
- `default_greeter_type`: `GreeterType.Lightdm`.

## Dependencies
- Imports profile enums and `Profile` base class.

## Integration role
- Exposes Deepin as a selectable DE with LightDM default.
- Supplements core DE with Deepin-native terminal and editor.

## Risks
- Profile hardcodes Xorg; if upstream defaults shift, this may become mismatched.
- Small package list may omit tools users expect unless inherited transitively.

## Study notes
- Straightforward declarative profile with no lifecycle hooks.
