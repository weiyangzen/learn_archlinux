# Research: sources/base-system/bluez/Makefile.am

## Purpose
Top-level automake orchestration for BlueZ daemons, libraries, plugins, docs, tests, and packaging artifacts.

## Important symbols/config
- Defines global flags/paths (`AM_CFLAGS`, `AM_LDFLAGS`, `confdir`, `pkglibexecdir`, systemd/dbus dirs).
- Builds primary binaries/libraries:
- `src/bluetoothd`, internal `libbluetooth-internal`, optional public `libbluetooth`.
- Internal helper libs: `gdbus`, `src/libshared-*`, optional internal/external ELL integration.
- Includes feature matrices via `include Makefile.plugins`, `Makefile.tools`, `Makefile.obexd`, `Makefile.mesh`.
- Massive manpage and rst distribution lists.
- Defines broad unit-test target set and `AM_TESTS_ENVIRONMENT`.
- Distcheck configure flags intentionally disable some host-coupled integrations.

## Dependencies
- Autotools, libtool, GLib, D-Bus, optional systemd/udev/CUPS/readline/ALSA/json-c/ELL/backtrace.

## Integration role
Central build graph and feature gate hub for entire BlueZ source tree.

## Risks
- High complexity and many conditionals increase maintenance burden.
- Feature-flag interaction errors can cause missing symbols or packaging drift.
- Manual lists (manpages/tests/sources) are sensitive to omissions.

## Study notes
- Core extension points: `builtin_modules` generation, sub-makefile includes, and feature toggles mirrored by configure options.
