# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/minimal.py

## Purpose
Defines `MinimalProfile`, a no-frills top-level installation profile with no additional behavior beyond base `Profile` defaults.

## Important symbols/config
- `MinimalProfile(Profile)`
- `__init__()`: sets name `Minimal` and `ProfileType.Minimal`.
- No custom packages, services, install hooks, or selection hooks.

## Dependencies
- `Profile`, `ProfileType` from `default_profiles.profile`.

## Integration role
- Represents the simplest top-level profile option in the profile system.
- Relies fully on generic `Profile` methods and shared installer pipeline.

## Risks
- Very low risk due to minimal logic.
- Behavior is entirely implicit; if defaults in base `Profile` change, this profile changes indirectly.

## Study notes
- Useful baseline when comparing behavior of richer profiles (desktop/server/xorg).
