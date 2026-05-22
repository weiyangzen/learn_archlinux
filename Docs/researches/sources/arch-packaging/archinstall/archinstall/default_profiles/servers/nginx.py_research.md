# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/nginx.py

## Purpose
Defines an Nginx server profile.

## Important symbols/config
- `NginxProfile(Profile)`
- Constructor name `Nginx`, type `ProfileType.ServerType`.
- `packages`: `['nginx']`
- `services`: `['nginx']`

## Dependencies
- `Profile`, `ProfileType`, `typing.override`

## Integration role
- Adds Nginx as a selectable default server stack in archinstall profiles.

## Risks
- Assumes standard package/service names remain stable.
- No TLS/site config provisioning included.

## Study notes
- Pure declaration profile; startup behavior depends on broader installer framework.
