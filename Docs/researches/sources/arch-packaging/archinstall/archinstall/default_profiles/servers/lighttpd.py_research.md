# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/lighttpd.py

## Purpose
Defines a Lighttpd server profile.

## Important symbols/config
- `LighttpdProfile(Profile)`
- Constructor name `Lighttpd`, type `ProfileType.ServerType`.
- `packages`: `['lighttpd']`
- `services`: `['lighttpd']`

## Dependencies
- `Profile`, `ProfileType`, `typing.override`

## Integration role
- Provides a lightweight web server option in the default server profile catalog.

## Risks
- No validation that default Lighttpd config is production-ready.
- Service assumption tied to systemd unit naming.

## Study notes
- Follows the same declarative pattern as nginx/httpd/tomcat modules.
