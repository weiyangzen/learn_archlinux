# Research: sources/base-system/bluez/mesh/mesh-io-mgmt.h

## Purpose
Declares the MGMT mesh IO backend API object.

## Important Symbols
- `extern const struct mesh_io_api mesh_io_mgmt;`

## Dependencies
- Depends on `mesh-io-api.h` type definition (`struct mesh_io_api`).

## Integration Role
- Included by `mesh-io.c` to populate backend selection table.

## Risks / Observations
- Minimal header; no include guards here (project-wide style in this tree relies on compile order and translation units).

## Study Notes
- Functionality lives entirely in `mesh-io-mgmt.c`; this header is linkage exposure only.
