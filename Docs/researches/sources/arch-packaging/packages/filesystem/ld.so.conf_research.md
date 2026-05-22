# Research: sources/arch-packaging/packages/filesystem/ld.so.conf

## Purpose
Dynamic linker include configuration.

## Important symbols/config
- Includes two directories:
- `/etc/ld.so.conf.d/*.conf`
- `/usr/lib/ld.so.conf.d/*.conf`

## Dependencies
- Consumed by `ldconfig`/runtime linker.

## Integration role
Defines extensible library search configuration split between admin and package-managed locations.

## Risks
- Wrong paths or unsafe additions can cause loader failures or unintended library precedence.

## Study notes
- Base file intentionally short; extension files hold most concrete path rules.
