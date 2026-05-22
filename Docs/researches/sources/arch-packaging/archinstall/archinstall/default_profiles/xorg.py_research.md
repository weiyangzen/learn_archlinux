# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/xorg.py

## Purpose
Defines `XorgProfile`, a simple profile that installs the minimal Xorg stack and marks graphics-driver/display-server capability metadata.

## Important symbols/config
- `XorgProfile(Profile)`
- `__init__(name='Xorg', profile_type=ProfileType.Xorg)`: sets `support_gfx_driver=True` and `display_server=DisplayServerType.Xorg`.
- `packages` property: returns `['xorg-server', 'xorg-xinit']`.
- `install()`: adds package list to installer session.

## Dependencies
- `Profile`, `ProfileType`, `DisplayServerType` from base profile module.
- Type-only runtime hook: `Installer`.

## Integration role
- Reusable building block for Xorg-based flows and package installation.
- Supplies display-server metadata consumed by higher-level orchestration (for example desktop profile logic).

## Risks
- Package responsibility overlaps with desktop-level conditional Xorg installation, creating potential duplication unless installer deduplicates package list.
- Narrow scope means additional Xorg configuration must be handled elsewhere.

## Study notes
- Uses `override` annotations and keeps logic intentionally minimal.
- Provides a clean reference implementation of a concrete `Profile` subclass.
