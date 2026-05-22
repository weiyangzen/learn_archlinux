# Research: sources/base-system/bluez/mesh/main.c

## Purpose
Daemon entrypoint: parses CLI options, selects IO backend, initializes D-Bus + mesh core, and manages process lifecycle/signals.

## Important symbols/config
- CLI options: `--io`, `--storage`, `--config`, `--nodetach`, `--debug`, `--dbus-debug`.
- IO parsing supports `auto`, `generic:hciX`, `unit:<path-or-id>`.
- Startup order: crypto availability check -> D-Bus connect -> acquire `org.bluez.mesh` -> `mesh_init` -> `dbus_init`.
- Shutdown path: `signal_handler` calls `mesh_cleanup`, exits main loop.

## Dependencies
- ELL mainloop/log/dbus.
- Mesh modules: `mesh_init`, `mesh_cleanup`, `dbus_init`, IO subsystem.

## Integration role
Top-level orchestrator that binds runtime configuration, bus registration, and backend IO selection.

## Risks
- Early-return paths must free `io_opts`/dbus resources correctly.
- Unit-test mode behavior differs (session bus + parent-death signal).

## Study notes
`mesh_crypto_check_avail` gate enforces platform crypto sanity before service activation.
