# Research: sources/base-system/bluez/mesh/mesh-io-unit.h

## Purpose
Declares the unit-test mesh IO backend API object.

## Important Symbols
- `extern const struct mesh_io_api mesh_io_unit;`

## Dependencies
- `struct mesh_io_api` from shared mesh IO API headers.

## Integration Role
- Included by `mesh-io.c` for backend table registration.

## Risks / Observations
- Header is intentionally tiny; functionality is all in implementation unit.

## Study Notes
- The unit backend is a test harness transport endpoint, not a production radio path.
