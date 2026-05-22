# Research: sources/base-system/bluez/monitor/control.h

## Purpose
Public API for monitor control-plane setup and MGMT message decoding.

## Important Symbols / Config
- Startup/runtime functions:
- `control_writer`, `control_reader`, `control_server`, `control_tty`, `control_rtt`, `control_tracing`.
- Runtime switches:
- `control_disable_decoding()`, `control_filter_index(uint16_t)`.
- Decoder entry:
- `control_message(uint16_t opcode, const void *data, uint16_t size)`.

## Dependencies
- Requires `<stdint.h>` and `bool` types in includers.

## Integration Role
- Imported by monitor main/CLI orchestration code to configure data sources and decode behavior.

## Risks
- API is function-centric with global state in implementation; concurrent independent monitor sessions are not naturally isolated.

## Study Notes
- Header is stable and focused on lifecycle operations rather than protocol details.
