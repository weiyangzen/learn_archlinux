# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/cockpit.py

## Purpose
Defines a server profile that installs and enables Cockpit web administration.

## Important symbols/config
- `CockpitProfile(Profile)`
- Constructor registers profile name `Cockpit` with `ProfileType.ServerType`.
- `packages`: `['cockpit', 'udisks2', 'packagekit']`
- `services`: `['cockpit.socket']`

## Dependencies
- `archinstall.default_profiles.profile.Profile`
- `archinstall.default_profiles.profile.ProfileType`
- `typing.override`

## Integration role
- Contributes one selectable server preset in archinstall’s default profile system.
- Socket activation (`cockpit.socket`) is used instead of a plain service unit.

## Risks
- Relies on package names matching Arch repositories.
- Assumes socket unit name remains `cockpit.socket`.

## Study notes
- No post-install provisioning; behavior is package/service declaration only.
