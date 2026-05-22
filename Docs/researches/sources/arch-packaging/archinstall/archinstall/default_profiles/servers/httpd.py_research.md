# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/httpd.py

## Purpose
Defines an Apache HTTP server profile.

## Important symbols/config
- `HttpdProfile(Profile)`
- Constructor name: `httpd` (lowercase), type `ProfileType.ServerType`.
- `packages`: `['apache']`
- `services`: `['httpd']`

## Dependencies
- `Profile`, `ProfileType`, `typing.override`

## Integration role
- Maps archinstall profile selection to Apache package installation and service enablement.

## Risks
- Mixed naming convention (profile `httpd`, package `apache`, service `httpd`) may confuse maintainers.
- No default hardening/config bootstrap included.

## Study notes
- Minimal declarative profile; no post-install or provisioning hooks.
