# Research: sources/base-system/bluez/mesh/mesh-io-api.h

## Purpose
Defines backend IO vtable and shared registration structures for mesh radio transport adapters.

## Important symbols/config
- Function pointer types: init/destroy/caps/send/register/deregister/cancel.
- Core structs: `mesh_io_api`, `mesh_io_reg`, `mesh_io`, `mesh_io_table`.
- `mesh_io` tracks interface index, callback tables, backend private state, and user hooks.

## Dependencies
- Consumed by `mesh-io.c` and specific backends (`generic`, `mgmt`, `unit`).

## Integration role
Abstraction layer enabling multiple radio backends under a common transmit/receive contract.

## Risks
- ABI drift across backends can cause runtime misbehavior without compile-time errors if signatures diverge subtly.

## Study notes
Compare with `mesh-io-generic.c` for a concrete backend implementation.
