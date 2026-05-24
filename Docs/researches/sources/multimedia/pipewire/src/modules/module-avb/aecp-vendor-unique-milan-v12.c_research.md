# Research: sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12.c

Source group: `group-025626-f3d910cb21ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-avb/aaf.h`
- **Purpose:** Defines packed AVTP AAF packet layout for audio payload transport.
- **Important symbols/config:** `struct avb_packet_aaf`; format codes (`AVB_AAF_FORMAT_*`), sample-rate codes (`AVB_AAF_PCM_NSR_*`), sparse/normal packet mode flags.
- **Dependencies/integration:** Consumed by AVB stream datapath/parsers; relies on `__BYTE_ORDER` branches for wire bitfields.
- **Risks/study notes:** C bitfield layout is compiler/ABI sensitive; endian branches reduce risk but still worth validating against capture traces.

## `sources/multimedia/pipewire/src/modules/module-avb/acmp.c`
- **Purpose:** ACMP protocol dispatcher and lifecycle glue for Legacy AVB vs Milan v1.2 modes.
- **Important symbols/config:** `acmp_cmds_legacy_avb`, `acmp_cmds_milan_v12`, `acmp_message()`, `acmp_periodic()`, `avb_acmp_register()`.
- **Dependencies/integration:** Bridges network ACMP packets to mode-specific handlers in `acmp-cmds-resps/*`; uses `server->avb_mode`, `server->entity_id`, ADP/MSRP-triggered event handlers (`handle_evt_tk_*`).
- **Risks/study notes:** Several paths intentionally `NULL`/`Not implemented`; unsupported command behavior depends on command parity (request/response bit). Good file to map protocol coverage gaps.

## `sources/multimedia/pipewire/src/modules/module-avb/acmp.h`
- **Purpose:** ACMP wire constants, status codes, timeouts, and packet structure.
- **Important symbols/config:** `AVB_ACMP_MESSAGE_TYPE_*`, `AVB_ACMP_STATUS_*`, timeout macros, `struct avb_packet_acmp`, getter/setter macros.
- **Dependencies/integration:** Shared by ACMP core and mode-specific command handlers.
- **Risks/study notes:** Header declares `acmp_fini_listener_stream()` while `acmp.c` exposes `acmp_fini_stream()`; verify API consistency.

## `sources/multimedia/pipewire/src/modules/module-avb/adp.c`
- **Purpose:** Implements ADP discovery/advertising state machine and entity cache.
- **Important symbols/config:** `struct entity` cache, `send_advertise()/send_departing()/send_discover()`, `check_timeout()`, `check_advertise()`, CLI `/adp/discover`.
- **Dependencies/integration:** Uses AEM entity/AVB interface descriptors for self-advertise payload; notifies ACMP (`handle_evt_tk_discovered/departed`) in Milan mode.
- **Risks/study notes:** Complex Milan available-index logic; one branch removes list link without immediate free (review for ownership/leak intent).

## `sources/multimedia/pipewire/src/modules/module-avb/adp.h`
- **Purpose:** ADP protocol constants and wire struct declarations.
- **Important symbols/config:** message types (`ENTITY_AVAILABLE/DEPARTING/DISCOVER`), capability bitmasks, `struct avb_packet_adp`.
- **Dependencies/integration:** Used by ADP runtime and descriptor initialization.
- **Risks/study notes:** Capability bits are central interoperability contract; verify they match descriptor model.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-control-value-units.h`
- **Purpose:** Minimal constants for linear `uint8` control encoding.
- **Important symbols/config:** size/type/count macros for control payload sizing.
- **Dependencies/integration:** Likely helper for control command handlers.
- **Risks/study notes:** Very narrow coverage; broader unit/value families live elsewhere.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-controls.h`
- **Purpose:** Defines AEM control value types, unit codes, and standardized control-type IDs.
- **Important symbols/config:** `AECP_AEM_CTRL_*` value types; `AEM_CTRL_TYPE_*` 64-bit control IDs; Identify control defaults.
- **Dependencies/integration:** Referenced by descriptor construction and control command handlers.
- **Risks/study notes:** Some typos/inconsistent prefixes (`AEPC_*`, `MEIDA`); treat as potential maintenance hazard.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-descriptors.h`
- **Purpose:** Canonical descriptor IDs and packed descriptor body layouts (IEEE 1722.1 AEM model).
- **Important symbols/config:** `AVB_AEM_DESC_*` IDs; all major descriptor structs (`entity`, `configuration`, `stream`, `avb_interface`, `control`, etc.).
- **Dependencies/integration:** Used everywhere: descriptor builder, AECP READ_DESCRIPTOR, command handlers.
- **Risks/study notes:** Zero-length trailing arrays require precise size bookkeeping when allocating/serializing.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-milan.h`
- **Purpose:** Milan-specific AEM constants.
- **Important symbols/config:** `AECP_AEM_MILAN_MAX_CONTROLLER`.
- **Dependencies/integration:** Sizes unsolicited-notification controller table in state structs.
- **Risks/study notes:** Hard cap of 16 controllers affects subscription scalability.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-state.h`
- **Purpose:** Runtime state extensions layered over static descriptors.
- **Important symbols/config:** lock state, unsolicited notification registry, per-descriptor counters/dirty flags, stream started state, ACMP status embedding.
- **Dependencies/integration:** `descriptor->ptr` points to state + descriptor body; AECP periodic uses dirty flags to emit unsolicited updates.
- **Risks/study notes:** “State-then-descriptor” memory contract is critical; any layout mismatch breaks casting assumptions.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem-types.h`
- **Purpose:** AEM command code/status constants.
- **Important symbols/config:** `AVB_AECP_AEM_CMD_*`, `AVB_AECP_AEM_STATUS_*`, `AVB_AEM_ACQUIRE_ENTITY_PERSISTENT_FLAG`.
- **Dependencies/integration:** Central opcode table for AECP AEM dispatcher.
- **Risks/study notes:** Comment notes command mapping drift (`TODO`); verify opcodes against target spec revision.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem.c`
- **Purpose:** AECP AEM command dispatch, shared command implementations, Milan periodic unsolicited emission.
- **Important symbols/config:** mode-specific `cmd_info_*` tables; `avb_aecp_aem_handle_command()`; `check_locked()`; dirty-mark periodic emit paths.
- **Dependencies/integration:** Calls many command modules in `aecp-aem-cmds-resps/`; interacts with descriptors/state, gPTP, stream/ACMP state.
- **Risks/study notes:** Lock comparison/endian handling should be reviewed carefully; many command slots intentionally unimplemented by mode.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-aem.h`
- **Purpose:** AEM packet/body structure definitions and helpers.
- **Important symbols/config:** stream-format decoder (`avb_aem_stream_format_decode`), stream-info flags unions, all major AEM payload structs, command type macros.
- **Dependencies/integration:** Shared wire contract for AECP AEM command/response handlers.
- **Risks/study notes:** Decoder currently uses conservative defaults for audio details; not full bit-level Annex decoding yet.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12.c`
- **Purpose:** Milan vendor-unique command dispatcher.
- **Important symbols/config:** protocol ID check, command table (`GET_MILAN_INFO`), `aecp_vendor_unique_milan_v12_handle_command()`.
- **Dependencies/integration:** Invoked from AECP top-level for vendor-unique commands in Milan mode.
- **Risks/study notes:** Only one command currently wired; unknown commands return NOT_IMPLEMENTED.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp-vendor-unique-milan-v12.h`
- **Purpose:** Milan vendor-unique wire format and constants.
- **Important symbols/config:** `AVB_AECP_MVU_PROTOCOL_ID_*`, command masks, `struct avb_packet_aecp_vendor_unique`.
- **Dependencies/integration:** Used by Milan vendor-unique handler.
- **Risks/study notes:** `r` bit reserved by spec; caller should enforce/ignore safely.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp.c`
- **Purpose:** Top-level AECP message router and generic reply fallback.
- **Important symbols/config:** `msg_info[]` dispatch table, `reply_not_implemented()`, vendor-unique mode gate.
- **Dependencies/integration:** Registered as server listener; forwards AEM commands/responses and vendor-unique commands.
- **Risks/study notes:** Many AECP message families are stubbed (`NULL` handlers), so interoperability scope is intentionally partial.

## `sources/multimedia/pipewire/src/modules/module-avb/aecp.h`
- **Purpose:** AECP header/message type definitions.
- **Important symbols/config:** `AVB_AECP_MESSAGE_TYPE_*`, `AVB_AECP_STATUS_*`, `struct avb_packet_aecp_header`.
- **Dependencies/integration:** Base include for AECP/AEM/Vendor-Unique protocol handling.
- **Risks/study notes:** Minimal interface; unregister prototype absent here (managed internally).

## `sources/multimedia/pipewire/src/modules/module-avb/avb-transport-loopback.h`
- **Purpose:** In-memory loopback transport backend for tests/non-privileged execution.
- **Important symbols/config:** packet ring (`AVB_LOOPBACK_MAX_PACKETS`), setup/send/get APIs, dummy `eventfd` sockets, `avb_transport_loopback`.
- **Dependencies/integration:** Drop-in `avb_transport_ops` alternative to raw AF_PACKET transport.
- **Risks/study notes:** Fixed queue size can overflow under burst tests; stream send is a no-op (timing/tx behavior not realistic).

## `sources/multimedia/pipewire/src/modules/module-avb/avb.c`
- **Purpose:** Public module constructor/destructor (`pw_avb_new`, `pw_avb_destroy`).
- **Important symbols/config:** context support lookup, properties/rules application, optional core connection, `avdecc_server_new`.
- **Dependencies/integration:** Entry point from PipeWire context into AVB server stack.
- **Risks/study notes:** On partial failures, cleanup paths matter; property migration (`vm.overrides`) is compatibility shim.

## `sources/multimedia/pipewire/src/modules/module-avb/avb.h`
- **Purpose:** Public AVB API surface.
- **Important symbols/config:** opaque `pw_avb` type and create/destroy functions.
- **Dependencies/integration:** Consumer-facing header.
- **Risks/study notes:** Intentionally thin API; most behavior configured via properties.

## `sources/multimedia/pipewire/src/modules/module-avb/avdecc.c`
- **Purpose:** Core server runtime: transport setup, socket I/O, periodic scheduler, protocol module registration.
- **Important symbols/config:** raw transport ops, `avdecc_server_new/free`, listener fanout macros, `DEFAULT_INTERVAL_MS`.
- **Dependencies/integration:** Central hub linking gPTP/MRP/AECP/ADP/ACMP/MAAP/MSRP/MVRP/MMRP and descriptor init.
- **Risks/study notes:** AF_PACKET/raw socket path is privilege/network dependent; BPF filter and multicast join correctness are critical for packet visibility.

## `sources/multimedia/pipewire/src/modules/module-avb/descriptors.c`
- **Purpose:** Builds static descriptor sets for Legacy AVB and Milan v1.2 entity models.
- **Important symbols/config:** `init_descriptor_legacy_avb()`, `init_descriptor_milan_v12()`, heavy use of `es_builder_add_descriptor`.
- **Dependencies/integration:** Consumes constants from `entity-model-milan-v12.h`; creates descriptors consumed by ADP/AECP/stream setup.
- **Risks/study notes:** Many hardcoded values/TODOs; verify field-width endian conversions (some `uint32_t` fields initialized with `htons` patterns).

## `sources/multimedia/pipewire/src/modules/module-avb/descriptors.h`
- **Purpose:** Declaration for descriptor initialization.
- **Important symbols/config:** `init_descriptors(struct server *)`.
- **Dependencies/integration:** Called after protocol module registration in server startup.
- **Risks/study notes:** Header comments already flag maintainability concerns (hardcoded model vs data-driven schema).

## `sources/multimedia/pipewire/src/modules/module-avb/entity-model-milan-v12.h`
- **Purpose:** Milan entity-model constants used to populate descriptors.
- **Important symbols/config:** `DSC_*` macros for entity/config/stream/audio/control/clock descriptors.
- **Dependencies/integration:** Primary config source for Milan path in `descriptors.c`.
- **Risks/study notes:** Large macro surface with TODOs and spec-offset notes; drift between comments and actual built descriptors is plausible.

## `sources/multimedia/pipewire/src/modules/module-avb/entity-model.h`
- **Purpose:** Small legacy/auxiliary header with AVB interface descriptor defaults.
- **Important symbols/config:** `DSC_AVB_INTERFACE_*` macros.
- **Dependencies/integration:** Overlaps with Milan model constants; unclear current primary usage.
- **Risks/study notes:** Duplication with `entity-model-milan-v12.h` can create inconsistent defaults.

## `sources/multimedia/pipewire/src/modules/module-avb/es-builder.c`
- **Purpose:** Descriptor builder abstraction that adds runtime state and stream objects per descriptor type/mode.
- **Important symbols/config:** mode tables (`es_builder_milan_v12`, `es_builder_legacy_avb`), stream descriptor preparation, AVB interface state init.
- **Dependencies/integration:** Wraps `server_add_descriptor`; creates streams (`server_create_stream`) and seeds counters/domain attributes.
- **Risks/study notes:** Builder callbacks encode critical invariants (state size/layout, stream creation side effects).

## `sources/multimedia/pipewire/src/modules/module-avb/es-builder.h`
- **Purpose:** Public interface for descriptor+state builder.
- **Important symbols/config:** `es_builder_add_descriptor(...)`.
- **Dependencies/integration:** Used by descriptor initialization code.
- **Risks/study notes:** Signature accepts raw pointer + size; callers must provide exact packed payload sizes.

## `sources/multimedia/pipewire/src/modules/module-avb/gptp.c`
- **Purpose:** gPTP management-client integration via ptp4l Unix datagram socket; tracks GM/currentDS/pathTrace and updates descriptor state.
- **Important symbols/config:** request/response cycle (`send_management_request`, `on_ptp_mgmt_data`), timeout invalidation, dirty-flag marking for unsolicited AECP updates.
- **Dependencies/integration:** Updates AVB_INTERFACE descriptor fields and emits `gm_changed` server event; queried by ADP/AECP GET_AVB_INFO/AS_PATH logic.
- **Risks/study notes:** Robustness depends on external ptp4l socket availability; state invalidation behavior is important for failover semantics.

## `sources/multimedia/pipewire/src/modules/module-avb/gptp.h`
- **Purpose:** gPTP/PTP management constants and packed message structs.
- **Important symbols/config:** PTP management IDs (`PARENT_DATA_SET`, `PATH_TRACE_LIST`, etc.), `struct ptp_management_msg`, helper API declarations.
- **Dependencies/integration:** Shared by gPTP implementation and callers querying clock/GM/path trace.
- **Risks/study notes:** Wire structs are packed and endian-sensitive; keep aligned with ptp4l/pmc expectations.

## `sources/multimedia/pipewire/src/modules/module-avb/iec61883.h`
- **Purpose:** Packed AVTP IEC 61883 packet layout for non-AAF media payloads.
- **Important symbols/config:** `struct avb_packet_iec61883` including CIP-related fields and endian bitfields.
- **Dependencies/integration:** Used by stream datapath for IEC61883 framing/parsing.
- **Risks/study notes:** Same bitfield portability concern as AAF header; verify against live captures.

## `sources/multimedia/pipewire/src/modules/module-avb/internal.h`
- **Purpose:** Core internal API/types for AVB server, transport ops, descriptor storage, listener events.
- **Important symbols/config:** `struct server`, `struct descriptor`, `enum avb_mode`, transport vtable, descriptor helpers (`server_add_descriptor`, `server_find_descriptor`).
- **Dependencies/integration:** Foundational include for almost all module files.
- **Risks/study notes:** Descriptor memory model (`state_size + body`) is a key contract across AECP/es-builder/descriptors.

## `sources/multimedia/pipewire/src/modules/module-avb/maap.c`
- **Purpose:** Implements MAAP address reservation/probe/announce/defend state machine with persisted state.
- **Important symbols/config:** states (`IDLE/PROBE/ANNOUNCE`), timeout macros, conflict detection, `avb_maap_reserve/get_address`.
- **Dependencies/integration:** Uses AVB socket path and periodic timer; provides stream destination MAC allocation source.
- **Risks/study notes:** Randomized timing/probe behavior affects startup determinism; persistence parse/save correctness matters across restarts.

## `sources/multimedia/pipewire/src/modules/module-avb/maap.h`
- **Purpose:** MAAP constants, packet struct, and public MAAP API.
- **Important symbols/config:** MAAP multicast MAC, message types, packet getter/setter macros.
- **Dependencies/integration:** Consumed by MAAP runtime and callers reserving/getting addresses.
- **Risks/study notes:** Macros directly write network-order fields; misuse can corrupt wire encoding.

## `sources/multimedia/pipewire/src/modules/module-avb/mmrp.c`
- **Purpose:** MMRP packet handling and attribute-state wiring to generic MRP engine.
- **Important symbols/config:** parse callbacks (`mmrp_check_header`, `mmrp_process`), dispatch for `SERVICE_REQUIREMENT` and `MAC`, `avb_mmrp_attribute_new`.
- **Dependencies/integration:** Relies on `avb_mrp_*` framework; runs via socket listener.
- **Risks/study notes:** Attribute matching is exact-value based; any missing type coverage drops events.

## `sources/multimedia/pipewire/src/modules/module-avb/mmrp.h`
- **Purpose:** MMRP protocol declarations and attribute wrappers.
- **Important symbols/config:** Ethernet type/MAC, attribute type constants, packet structs, `struct avb_mmrp_attribute`.
- **Dependencies/integration:** API surface for MMRP registration and attribute creation.
- **Risks/study notes:** Only two attribute types are supported by current validity macro; extension needs parser+dispatch updates.

