# Research: `sources/base-system/bluez/src/shared/bap.c`

## Purpose
Implements BlueZ shared-layer Bluetooth Audio Profile (BAP) runtime for both unicast and broadcast audio: PACS/ASCS GATT database construction, remote discovery/attach, stream lifecycle, ASE control point request/response handling, BIS/BASE parsing, and QoS translation between BAP and ISO structures.

## Important Symbols and Config
- Core structs: `bt_bap`, `bt_bap_db`, `bt_bap_pac`, `bt_bap_stream`, `bt_bap_endpoint`, `bt_bap_req`.
- Service builders: `pacs_new()`, `ascs_new()`, `bap_db_new()`.
- Request machinery: `bap_req_new()`, `bap_queue_req()`, `bap_send()`, `bap_cp_notify()`.
- State machine helpers: `stream_set_state()`, `bap_stream_state_changed()`, `bap_ucast_set_state()`, `bap_bcast_set_state()`.
- Public stream API: `bt_bap_stream_*` family (config/qos/enable/start/disable/stop/metadata/release/io/linking).
- PAC API: `bt_bap_add_*pac*`, `bt_bap_remove_pac()`, `bt_bap_select()`, `bt_bap_pac_get_*()`.
- Broadcast helpers: `bt_bap_stream_get_base()`, `bt_bap_parse_base()`, `bt_bap_verify_bis()`, `bt_bap_req_bcode()`.
- Constants:
  - `NUM_SINKS`, `NUM_SOURCE`, `NUM_ASES` shape local ASCS server exposure.
  - `BAP_PROCESS_TIMEOUT` controls deferred queue processing.
  - Codec/LTV helpers for frequency/duration/channel allocation/frame length matching.

## Dependencies
- BlueZ shared stack: `att.h`, `gatt-db.h`, `gatt-client.h`, `gatt-server.h`, `ascs.h`, `bap-defs.h`, `bap-debug.h`, `io.h`, `queue.h`, `timeout.h`, `util.h`.
- Bluetooth primitives: `bluetooth/bluetooth.h`, `bluetooth/uuid.h`.
- Heavy use of queue iteration and iovec/LTV serializers/parsers.

## Integration Role
- Acts as the central BAP control-plane engine used by higher layers/drivers.
- Bridges local capability registration to GATT notifications (PACS/ASCS) and remote peer capability discovery into actionable stream objects.
- Encapsulates ASCS control point op validation, server-side responses, and client-side command batching/grouping with MTU checks.
- Manages stream IO FD attachment and coordinated behavior across linked streams (CIG/CIS or broadcast linking).
- Supports broadcast source/sink workflows including BASE generation/verification and bcode callback dispatch.

## Risks and Edge Cases
- Return-value inconsistencies likely defects:
  - `bt_bap_state_unregister()` returns `false` even after successful removal.
  - `bt_bap_bis_cb_unregister()` returns `false` even after successful removal.
  - `bt_bap_bcode_cb_unregister()` returns `false` even after successful removal.
- `bt_bap_pac_get_vendor_codec()` writes `*vid = pac->codec.cid` (appears to use CID instead of VID).
- `bap_attach_att()` ignores its `att` parameter and registers disconnect handler on `bap->att`; client attach paths may have `bap->att == NULL`.
- Complex state transitions are split across notification timing, pending state queue, and IO callbacks; sequencing bugs are plausible during rapid disconnect/release/reconfigure cycles.
- Request grouping by opcode and MTU is efficient but makes error attribution dependent on CP response packing.

## Study Notes
- Read with a “two-mode” mental model: unicast (`ASE`/ASCS CP driven) vs broadcast (local state + BASE/BIS utilities).
- Start from public APIs in `bap.h`, then map each API to internal `stream_ops` dispatch.
- For debugging behavior regressions, inspect in this order: `bap_cp_notify()` -> stream state setters -> `bap_stream_state_changed()` -> IO attach/detach path.
- For capability matching issues, inspect `bap_parse_pacs()`, `bt_bap_select()`, `bt_bap_verify_bis()`, and LTV merge/extract helpers.
