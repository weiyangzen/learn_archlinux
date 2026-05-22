# Research: sources/base-system/bluez/mesh/mesh-io-generic.h

## Purpose
Exports the generic/raw-HCI mesh IO backend symbol.

## Important symbols/config
- `extern const struct mesh_io_api mesh_io_generic;`

## Dependencies
- Requires `mesh-io-api.h` types and generic backend implementation.

## Integration role
Registration hook used by core IO selection logic.

## Risks
- Minimal header; risk mainly from backend implementation incompatibility.

## Study notes
Use with `mesh-io-generic.c` for full behavior.
