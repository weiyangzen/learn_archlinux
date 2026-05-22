# Research: sources/base-system/bluez/Makefile.mesh

## Purpose
Automake fragment defining Bluetooth Mesh daemon build/install rules when mesh support is enabled.

## Important symbols/config
- Guarded by `if MESH`.
- Installs mesh config/service files under `DATAFILES`/`SYSTEMD` conditionals.
- Builds `mesh/bluetooth-meshd` from `mesh_sources` plus `mesh/main.c`.
- Links against `src/libshared-ell.la`, `$(ell_ldadd)`, and `-ljson-c`.
- Optional manpage `doc/bluetooth-meshd.8`.

## Dependencie## Dependencie## Dependencie## Dependencie## Dependencie## Dependencie## Dependencie## Dependencie## Dependenciele
Isolates mesh subsystem build logic from core daemon/tool build files.

## Risks
- Feature flag mismatch (`MESH` enabled without crypto/runtime prerequisites) can yield runtime gaps.
- Large `mesh_sources` list requires manual upkeep when files move.

## Study notes
Useful map of mesh-daemon internal module boundaries (`net`, `crypto`, `provision`, `dbus`, `manager`, etc.).
