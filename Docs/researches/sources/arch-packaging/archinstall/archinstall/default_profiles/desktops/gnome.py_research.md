# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/gnome.py

## Purpose
Defines `GnomeProfile`, a Wayland-oriented GNOME desktop environment profile.

## Important symbols/config
- `GnomeProfile(Profile)` with:
- Name: `GNOME`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `packages`: `gnome`, `gnome-tweaks`.
- `default_greeter_type`: `GreeterType.Gdm`.

## Dependencies
- Depends on core profile framework symbols.

## Integration role
- Maps GNOME selection to GDM greeter and concise package set.
- Keeps profile declarative and aligned with GNOME’s integrated stack model.

## Risks
- Lean package list may vary in completeness based on Arch meta-package composition.
- Explicit Wayland setting could conflict on hardware requiring fallback sessions.

## Study notes
- `gnome-tweaks` inclusion indicates expectation of user customization after install.
