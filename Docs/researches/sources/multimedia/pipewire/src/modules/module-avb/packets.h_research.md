# Research: sources/multimedia/pipewire/src/modules/module-avb/packets.h

Source group: `group-025627-0b58ba39fe5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-avb/mrp.c`
- **Purpose**: Core MRP engine (state machines + timers + packet parser) shared by MSRP/MVRP. Manages per-attribute applicant/registrar state and emits protocol events/notifications.
- **Important symbols/config**:
  - Timers: `MRP_JOINTIMER_MS`, `MRP_LVTIMER_MS`, `MRP_LVATIMER_MS`, `MRP_PERIODTIMER_MS`.
  - State containers: internal `struct attribute`, `struct mrp`, `fsm_leave_all_timer`.
  - Key APIs: `avb_mrp_parse_packet`, `avb_mrp_attribute_update_state`, `avb_mrp_attribute_{begin,join,leave}`, `avb_mrp_lva_tx_pending`.
  - Event/name helpers: `avb_mrp_event_name`, state-name helpers.
- **Dependencies**: PipeWire/SPA loop/list/hook primitives; `mrp.h` constants and packet layouts; server periodic callback via `server_events`.
- **Integration role**: Central coordination point. MSRP/MVRP register attributes against this engine, receive state transitions/notify callbacks, and consume `pending_send` to encode outbound vectors.
- **Risks**:
  - Dense switch-based FSM logic is easy to regress; subtle mis-mapping of events changes wire behavior.
  - `avb_mrp_attribute_rx_event` uses direct array indexing (`map[event]`) with no bounds guard.
  - Timing behavior depends on periodic callback cadence and realtime clock assumptions.
  - Minor logging bug risk: APP log prints registrar-state name for applicant transition target.
- **Study notes**:
  - Read registrar transitions first (Table 10-4 comments), then applicant transitions.
  - Track LVA flow end-to-end: `mrp_periodic` sets `lva_tx_pending`, encoders copy to vector `lva` bit.
  - Parser packs/unpacks base-6 events and base-4 params per 802.1Q vector encoding.

## `sources/multimedia/pipewire/src/modules/module-avb/mrp.h`
- **Purpose**: Public contract for MRP core: packet structs, state/event constants, attribute/event APIs, parser callback interface.
- **Important symbols/config**:
  - Wire structs: `avb_packet_mrp{,_hdr,_vector,_footer}`.
  - Constants for applicant/registrar states, global events, attribute events, send/notify codes.
  - `struct avb_mrp_attribute`, `struct avb_mrp_parse_info`, `struct avb_mrp_events`.
- **Dependencies**: `packets.h` (Ethernet headers), `internal.h` (server/type glue).
- **Integration role**: Shared protocol ABI used by MSRP/MVRP and any future MRP-based module.
- **Risks**:
  - Bitfield layout depends on endianness macros; portability mistakes are costly.
  - Constant tables must stay aligned with FSM code in `mrp.c`.
- **Study notes**:
  - Treat this as the canonical enum/code map when reading logs and encoders.
  - `avb_mrp_lva_tx_pending()` comment explains why encoders expose LVA bit.

## `sources/multimedia/pipewire/src/modules/module-avb/msrp.c`
- **Purpose**: MSRP protocol implementation on top of MRP for Talker/Listener/Domain registration and Milan-specific control-plane effects.
- **Important symbols/config**:
  - Multicast/ethertype: `msrp_mac`, `AVB_MSRP_ETH`.
  - Dispatch table per attr type (`process`, `encode`, `notify`).
  - Parser hooks: `msrp_check_header`, `msrp_attr_event`, `msrp_process`.
  - Notify handlers bridge into ACMP/AECP state updates (`handle_evt_*`, `avb_aecp_aem_mark_stream_info_dirty`).
- **Dependencies**: `mrp.*`, `msrp.h`, `stream.h`, `acmp.h`, `aecp-aem*.h`, server socket/send helpers.
- **Integration role**:
  - RX path: socket -> `avb_mrp_parse_packet` -> attribute update/state transition.
  - TX path: MRP `.event` callback -> encode pending attributes -> `avb_server_send_packet`.
  - Control coupling: listener/talker transitions drive stream activation/deactivation and Milan registration semantics.
- **Risks**:
  - Strong coupling to Milan mode conditionals; mode drift can break interoperability.
  - Encoding math assumes valid `pending_send` (`-1` transform); invalid states would corrupt event coding.
  - Lifetime/list correctness is critical (`struct attr` embedded in MRP user area + local list).
- **Study notes**:
  - Follow one attribute type end-to-end (e.g., LISTENER) through `process_*`, `notify_*`, `encode_*`.
  - Domain mismatch auto-readjust logic is Milan-specific and intentionally aggressive.

## `sources/multimedia/pipewire/src/modules/module-avb/msrp.h`
- **Purpose**: MSRP wire formats/constants and module-facing attribute types.
- **Important symbols/config**:
  - Ethertype/multicast: `AVB_MSRP_ETH`, `AVB_MSRP_MAC`.
  - Attr types: TALKER_ADVERTISE, TALKER_FAILED, LISTENER, DOMAIN.
  - Packet structs for talker/fail/listener/domain.
  - Listener params (`ASKING_FAILED`, `READY`, etc.) and fail codes.
  - `struct avb_msrp_attribute` union payload.
- **Dependencies**: `internal.h`, `mrp.h`.
- **Integration role**: Defines data contract consumed by stream/MSRP logic and MRP encoder/decoder callbacks.
- **Risks**:
  - Packed structs + bitfields require strict wire compatibility checks.
  - Fail/listener param values are protocol-significant; mismatches break peer behavior.
- **Study notes**:
  - Keep this alongside IEEE/Milan tables when validating announced values.

## `sources/multimedia/pipewire/src/modules/module-avb/mvrp.c`
- **Purpose**: MVRP implementation for VLAN ID registration using shared MRP engine.
- **Important symbols/config**:
  - Single attr type dispatch: `AVB_MVRP_ATTRIBUTE_TYPE_VID`.
  - Parser hooks similar to MSRP (`mvrp_check_header`, `mvrp_attr_event`, `mvrp_process`).
  - Encode path sets MRP vector `lva` and event code from `pending_send`.
- **Dependencies**: `mvrp.h`, `mrp.h`, server loop/socket helpers.
- **Integration role**:
  - RX: parse MVRP messages and map to MRP attribute RX events.
  - TX: send pending VID declarations when MRP triggers event cycle.
- **Risks**:
  - `struct attr` has `mvrp` pointer but constructor does not initialize it; `mvrp_notify` dereferences it (null/garbage risk).
  - In `mvrp_event`, `pending_send` is not cleared after encode, unlike MSRP; may cause repeated sends.
- **Study notes**:
  - Compare against `msrp.c` patterns to spot likely copy/port omissions (pointer init, send reset).

## `sources/multimedia/pipewire/src/modules/module-avb/mvrp.h`
- **Purpose**: MVRP constants, packet shapes, and attribute wrapper API.
- **Important symbols/config**:
  - Ethertype/multicast: `AVB_MVRP_ETH`, `AVB_MVRP_MAC`.
  - Packet header `avb_packet_mvrp_msg` and payload `avb_packet_mvrp_vid`.
  - Type guard macro allows only VID type.
- **Dependencies**: `mrp.h`, `internal.h`.
- **Integration role**: Minimal schema used by stream input VLAN registration and MVRP module encode/decode.
- **Risks**:
  - Narrow type model (VID only) is intentional but limits extensibility.
- **Study notes**:
  - Good reference for how lightweight an MRP-based protocol binding can be.

## `sources/multimedia/pipewire/src/modules/module-avb/packets.h`
- **Purpose**: Shared low-level AVB/AVTP/Ethernet packet constants and common headers.
- **Important symbols/config**:
  - AVTP subtype constants (`AVB_SUBTYPE_*`).
  - Header structs: `avb_ethernet_header`, `avb_frame_header`, `avb_packet_header`.
  - Bitfield access macros for packet header fields/length.
- **Dependencies**: standard `<arpa/inet.h>`.
- **Integration role**: Foundational wire-format definitions used across AVB modules.
- **Risks**:
  - Bitfield + endianness correctness is critical; compiler/platform differences can break wire parsing.
- **Study notes**:
  - Validate `AVB_PACKET_GET/SET_*` behavior in both endian modes when porting.

## `sources/multimedia/pipewire/src/modules/module-avb/srp.c`
- **Purpose**: Minimal SRP registration shell tying lifecycle to server events.
- **Important symbols/config**:
  - `struct srp` stores server pointer + listener.
  - `avb_srp_register` allocates/registers; `srp_destroy` cleans up.
- **Dependencies**: server listener API via `internal.h`/module infra.
- **Integration role**: Placeholder module boundary; currently lifecycle-only, no protocol I/O/state machine logic here.
- **Risks**:
  - Functionality gap if callers expect full SRP behavior from this unit alone.
- **Study notes**:
  - Treat as scaffold; substantive SRP behavior is in MRP/MSRP/MVRP + stream interactions.

## `sources/multimedia/pipewire/src/modules/module-avb/srp.h`
- **Purpose**: Tiny SRP public header exposing registration entry point.
- **Important symbols/config**: `int avb_srp_register(struct server *server);`
- **Dependencies**: `internal.h`.
- **Integration role**: Allows server bootstrap to include SRP module.
- **Risks**: None beyond matching implementation signature.
- **Study notes**: Straightforward wrapper header.

## `sources/multimedia/pipewire/src/modules/module-avb/stream.c`
- **Purpose**: AVTP data-plane implementation connecting PipeWire streams to AVB network sockets, plus stream lifecycle and MSRP/MVRP attribute wiring.
- **Important symbols/config**:
  - TX pacing: `AVB_FLUSH_TICK_NS`, `on_flush_tick`, `pad_ringbuffer_with_silence`.
  - Dual TX formats: `flush_write_milan_v12` (AAF) vs `flush_write_legacy` (IEC61883).
  - PDU setup: `setup_pdu_milan_v12`, `setup_pdu_legacy`, `setup_msg`.
  - RX handlers: `handle_aaf_packet`, `handle_iec61883_packet`.
  - Lifecycle: `server_create_stream`, `stream_activate`, `stream_deactivate`.
  - Counter dirty-marking helpers tie into AECP unsolicited counter reporting.
- **Dependencies**:
  - Linux packet/socket APIs, SCM_TXTIME, PipeWire `pw_stream`, SPA ringbuffer/audio POD.
  - Protocol modules: MSRP/MVRP/MAAP, AAF/IEC61883 headers, AECP/ACMP state modules.
- **Integration role**:
  - Bridges control plane and media plane: ACMP/MSRP determine when streams activate; active streams exchange AVTP frames and update AEM counters/stream-info dirtiness.
  - Input streams register listener + VLAN + observed talker attrs; output streams register talker attrs and react to listener presence.
- **Risks**:
  - Real-time timing path is sensitive to clock source (`CLOCK_TAI`/`CLOCK_MONOTONIC`) and scheduler jitter.
  - Ringbuffer overrun/underrun handling trades fidelity for continuity (intentional silence fill).
  - Complex ownership/lifetime across stream descriptors and attached MRP attributes can leak or double-free if altered incorrectly.
  - Large behavioral surface split by AVB mode (legacy vs Milan v1.2).
- **Study notes**:
  - Start with top file commentary; it documents design intent and counter semantics.
  - Trace one output stream activation through MAAP -> MSRP advertise -> timer-driven TX.
  - Compare input/output attribute setup in `server_create_stream` for Milan-specific intent.

## `sources/multimedia/pipewire/src/modules/module-avb/stream.h`
- **Purpose**: Stream runtime struct and API for create/activate/deactivate.
- **Important symbols/config**:
  - `struct stream` aggregates PipeWire stream, AF_PACKET I/O, timer state, PDU buffers, ringbuffer, audio format.
  - Buffer constants: `BUFFER_SIZE`.
  - Exposed APIs: `server_create_stream`, `stream_destroy`, `stream_activate`, `stream_deactivate`, `stream_activate_virtual`.
- **Dependencies**: socket headers, SPA ringbuffer/audio format, PipeWire; includes `msrp.h`, `mvrp.h`, `maap.h`.
- **Integration role**: Shared state backbone used by stream data-plane and higher control modules.
- **Risks**:
  - Highly stateful struct; field invariants (e.g., `pdu_period`, `flush_timer`, `source`) must remain synchronized.
- **Study notes**:
  - Use as field map while reading `stream.c`; many subtle transitions are expressed by mutating this struct.

## `sources/multimedia/pipewire/src/modules/module-avb/utils.h`
- **Purpose**: Small AVB utility helpers for ID/MAC format/parse and array sizing.
- **Important symbols/config**:
  - `avb_utils_format_id`, `avb_utils_parse_id`.
  - `avb_utils_format_addr`, `avb_utils_parse_addr`.
  - `ARRAY_SIZE`.
- **Dependencies**: SPA JSON parsing helpers, `internal.h`.
- **Integration role**: Logging/debug/user-config parsing support used across AVB modules.
- **Risks**:
  - Parsing expects specific string formats; invalid JSON/string quoting paths return `-EINVAL`.
- **Study notes**:
  - Helpful for interpreting log outputs (`stream_id`, MAC) when tracing control/data-plane behavior.

