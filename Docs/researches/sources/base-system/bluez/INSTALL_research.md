# Research: sources/base-system/bluez/INSTALL

## Purpose
Generic GNU autotools installation instructions template.

## Important symbols/config
- Standard `configure`/`make`/`make check`/`make install` flow.
- Documents common configure switches (`--prefix`, `--exec-prefix`, `--host`, `--build`, etc.).
- Describes `distclean` vs `maintainer-clean` behavior.

## Dependencies
- Autoconf/automake conventions.

## Integration role
Baseline installation reference for source consumers and package maintainers.

## Risks
- Generic guidance may omit BlueZ-specific options captured in `README` and `bootstrap-configure`.
- Users can misapply defaults for distro-style packaging.

## Study notes
- Treat as foundational autotools reference; BlueZ-specific policy is in `README`/`HACKING`.
