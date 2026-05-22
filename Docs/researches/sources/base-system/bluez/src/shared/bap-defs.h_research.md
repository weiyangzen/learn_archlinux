# Research: `sources/base-system/bluez/src/shared/bap-defs.h`

## Purpose
Shared foundational data definitions for BlueZ BAP (Basic Audio Profile): role bitmasks, stream state constants, codec ID struct, LTV struct, and QoS data models for unicast/broadcast.

## Important Symbols / Configuration
- Role bits: `BT_BAP_SINK`, `BT_BAP_SOURCE`, broadcast role flags.
- Stream types/states: `BT_BAP_STREAM_TYPE_*`, `BT_BAP_STREAM_STATE_*`.
- Config constants: target latency and PHY bits.
- Wire-friendly structs:
  - `struct bt_bap_codec`
  - `struct bt_ltv`
- QoS models:
  - `struct bt_bap_io_qos`
  - `struct bt_bap_ucast_qos`
  - `struct bt_bap_bcast_qos`
  - `struct bt_bap_qos` union

## Dependencies
- Uses `BIT()` macro and `struct iovec` from broader BlueZ/system headers included by consumers.
- `__packed` fallback provided locally.

## Integration Role
- Included by `bap.h` and reused across shared BAP implementation, LC3 helpers, and audio profiles.
- Serves as common schema between control path and transport/session setup code.

## Risks / Observations
- Some bit names are terse (`BT_BAP_CONFIG_PHY_CODEC`) and require spec context to avoid misuse.
- Broadcast QoS struct includes pointer fields (`bcode`) that require external ownership/lifetime discipline.

## Study Notes
- This header is intentionally spec-shaped and low-level; behavior/state transitions are implemented elsewhere (`bap.c`, profile logic).
