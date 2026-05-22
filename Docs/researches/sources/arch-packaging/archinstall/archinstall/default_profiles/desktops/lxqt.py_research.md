# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/lxqt.py

## Purpose
Defines `LxqtProfile`, an Xorg LXQt desktop profile with explicit greeter policy.

## Important symbols/config
- `LxqtProfile(Profile)` with:
- Name: `Lxqt`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Xorg`
- `support_gfx_driver=True`
- Inline note documents greeter decision: SDDM chosen as officially supported over LightDM.
- `packages`: `lxqt`, `breeze-icons`, `oxygen-icons`, `xdg-utils`, `ttf-freefont`, `l3afpad`, `slock`.
- `default_greeter_type`: `GreeterType.Sddm`.

## Dependencies
- Uses profile enums/base class only.

## Integration role
- Encodes policy-level decision from upstream LXQt guidance directly in profile.
- Ensures installer defaults to supported login manager for LXQt.

## Risks
- Policy comment references external issue; stale assumptions are possible over time.
- Package/theme choices may become inconsistent with latest LXQt recommendations.

## Study notes
- Valuable example where comments capture rationale, not just behavior.
