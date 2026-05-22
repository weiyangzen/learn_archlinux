# Research: sources/base-system/bluez/tools/mesh-gatt/onoff-model.h

## Purpose
Declares Generic OnOff model IDs, opcodes, and local helper entry points.

## Important Symbols / Config
- Model IDs: `GENERIC_ONOFF_SERVER_MODEL_ID` (`0x1000`), `GENERIC_ONOFF_CLIENT_MODEL_ID` (`0x1001`).
- Opcodes: `GET`, `SET`, `SET_UNACK`, `STATUS` (`0x8201`-`0x8204`).
- APIs: `onoff_set_node`, `onoff_client_init`.

## Dependencies
- Coupled with mesh opcode helpers and node model registration logic.

## Integration Role
Provides constant mapping for CLI/model handler implementation in `onoff-model.c`.

## Risks
- `onoff_set_node` is declared but implementation file uses `cmd_set_node`; potential stale API exposure.

## Study Notes
Useful as a compact reference when crafting test vectors for access-layer traffic.
