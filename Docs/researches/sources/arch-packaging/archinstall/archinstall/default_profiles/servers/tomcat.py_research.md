# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/servers/tomcat.py

## Purpose
Defines a Tomcat application server profile.

## Important symbols/config
- `TomcatProfile(Profile)`
- Constructor name `Tomcat`, type `ProfileType.ServerType`.
- `packages`: `['tomcat10']`
- `services`: `['tomcat10']`

## Dependencies
- `Profile`, `ProfileType`, `typing.override`

## Integration role
- Provides Java application-server preset mapped to Arch’s Tomcat 10 package/service naming.

## Risks
- Version-coupled package naming (`tomcat10`) may require updates when distro defaults shift.
- No JVM tuning or connector hardening in profile logic.

## Study notes
- Declarative service profile; operational tuning is expected outside this module.
