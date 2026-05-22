# Research: `sources/base-system/bluez/src/shared/bap.h`

## Purpose
Declares the shared BAP API used by BlueZ components to register capabilities, manage sessions and streams, track state changes, parse broadcast BASE data, and map BAP QoS to ISO QoS.

## Important Symbols and Config
- Opaque types: `bt_bap`, `bt_bap_pac`, `bt_bap_stream`.
- Callback families:
  - Session lifecycle/debug: `bt_bap_func_t`, `bt_bap_ready_func_t`, `bt_bap_debug_func_t`.
  - PAC selection/config: `bt_bap_pac_select_t`, `bt_bap_pac_config_t`, `bt_bap_pac_ops`.
  - Stream events/state: `bt_bap_state_func_t`, `bt_bap_connecting_func_t`, `bt_bap_stream_func_t`.
  - Broadcast/BIS/bcode: `bt_bap_bis_func_t`, `bt_bap_bcode_func_t`, `bt_bap_bcode_reply_t`.
- Config structures:
  - `bt_bap_pac_qos` captures framing/phy/retrans/latency/presentation delay/location/context.
- Key exported globals/functions:
  - `extern struct bt_iso_qos bap_sink_pa_qos`.
  - PAC management (`bt_bap_add_*pac*`, remove/getters, set ops).
  - Session attach/detach/register APIs.
  - Full stream operation APIs (`config/qos/enable/start/disable/stop/metadata/release/io/linking`).
  - Broadcast helpers (`bt_bap_stream_get_base`, `bt_bap_parse_base`, BIS and bcode callback registries).
  - QoS conversion (`bt_bap_iso_qos_to_bap_qos`, `bt_bap_qos_to_iso_qos`).

## Dependencies
- Includes `stdbool.h`, `inttypes.h`, and `src/shared/bap-defs.h`.
- Uses external types from ATT/GATT/ISO/io queues through forward declarations and referenced structs.

## Integration Role
- Contract boundary between BAP engine implementation (`bap.c`) and upper-layer profiles/services.
- Defines extensibility points (`bt_bap_pac_ops`) for codec-specific selection/configuration behavior.
- Provides runtime callback registration model for service orchestration and telemetry.

## Risks and Edge Cases
- API breadth is large; misuse risk is high without strict lifecycle discipline (`new/ref/attach/stream ops/release/unref`).
- Several APIs rely on implied preconditions (e.g., attached client/valid stream state), enforced in implementation rather than in type system.
- Broadcast and unicast share many entry points; caller must choose the right path based on PAC type/session mode.

## Study Notes
- Treat this header as the canonical map for BAP responsibilities.
- Pair each API with `bap.c` implementation and state checks before integrating new call flows.
- For feature additions, start with `bt_bap_pac_ops` and state callback hooks rather than patching internal logic directly.
