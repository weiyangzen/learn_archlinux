# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/budgie.py

## Purpose
Defines `BudgieProfile`, a Budgie desktop environment profile with curated companion packages.

## Important symbols/config
- `BudgieProfile(Profile)` with:
- Name: `Budgie`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `packages`: `materia-gtk-theme`, `budgie`, `mate-terminal`, `nemo`, `nemo-fileroller`, `papirus-icon-theme`.
- `default_greeter_type`: `GreeterType.LightdmSlick`.

## Dependencies
- Imports profile primitives (`DisplayServerType`, `GreeterType`, `Profile`, `ProfileType`).

## Integration role
- Provides Budgie DE option in profile menu with a greeter aligned to Budgie-adjacent UX.
- Encodes theme/icon/file-manager defaults for out-of-box desktop completeness.

## Risks
- Wayland designation may need periodic validation against Budgie session reality in distro packages.
- Package set assumes ecosystem compatibility across versions.

## Study notes
- Simpler profile: no async selector, no service customization, no post-install hooks.
