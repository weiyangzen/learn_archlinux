# Research: sources/base-system/bluez/mesh/mesh-io.h

## Purpose
Public mesh IO interface/types shared by mesh core and network/model layers.

## Important Symbols
- `enum mesh_io_type`: backend choices (`UNIT_TEST`, `AUTO`, `MGMT`, `GENERIC`).
- `enum mesh_io_timing_type`: TX scheduling modes (`GENERAL`, `POLL`, `POLL_RSP`).
- `struct mesh_io_send_info`: timing parameters for send queue behavior.
- `struct mesh_io_recv_info`: metadata (addr/instant/channel/rssi) for inbound callbacks.
- API functions: `mesh_io_new`, `mesh_io_send`, `mesh_io_send_cancel`, register/deregister callbacks.

## Dependencies
- Uses fixed-width integer and bool types plus shared mesh constants.

## Integration Role
- Contract boundary between transport backends and higher mesh stack.

## Risks / Observations
- API implies singleton behavior (and implementation enforces it), but header does not state that explicitly.
- Timing unions require callers to set `type` and matching union branch correctly.

## Study Notes
- `MESH_IO_TX_COUNT_UNLIMITED` allows recurring transmissions for selected packet classes.
