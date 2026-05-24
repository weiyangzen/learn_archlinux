# Folder Research: sources/base-system/bluez/src/shared

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 94
- Recursive files: 94
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/src/shared/ad.c`

- Status: `OK`
- Implements BlueZ shared Advertisement Data (`bt_ad`) builder/parser logic for BLE/extended advertising payloads. It supports ingesting raw AD bytes (`bt_ad_new_with_data`), maintaining typed fields in queues, serializ...
- - `struct bt_ad`: owns max length, name, appearance, and queues for UUIDs/manufacturer/service/custom data.

### `sources/base-system/bluez/src/shared/ad.h`

- Status: `OK`
- Public interface and constants for BlueZ shared Advertisement Data helper (`bt_ad`). Defines AD type IDs, payload limits, data holder structs, and API for construction, mutation, serialization, and pattern matching.
- - Size limits: `BT_AD_MAX_DATA_LEN` (31), `BT_EA_MAX_DATA_LEN` (251), `BT_PA_MAX_DATA_LEN` (252).

### `sources/base-system/bluez/src/shared/ascs.h`

- Status: `OK`
- Defines shared constants and packed wire structs for ASCS (Audio Stream Control Service) command/response and ASE status payloads used by BlueZ BAP audio stack.
- - Response codes: `BT_ASCS_RSP_*`.

### `sources/base-system/bluez/src/shared/asha.c`

- Status: `OK`
- Implements shared ASHA (Audio Streaming for Hearing Aids) control helper on top of GATT client APIs. Handles service probing, characteristic discovery, start/stop/status ACP commands, volume write, and twin-device (le...
- - ASHA characteristic UUID constants: ROPs, ACP, status, volume, LE PSM out.

### `sources/base-system/bluez/src/shared/asha.h`

- Status: `OK`
- Declares ASHA shared control structures and API used by BlueZ profile layer for hearing-aid streaming control.
- - `enum bt_asha_state_t`: `ASHA_STOPPED`, `ASHA_STARTING`, `ASHA_STARTED`.

### `sources/base-system/bluez/src/shared/att-types.h`

- Status: `OK`
- Central ATT/GATT protocol constants header for BlueZ shared and higher-level components. Defines transport IDs, MTU bounds, opcodes, error codes, permissions, and common packed ATT PDU structs.
- - Transport and MTU: `BT_ATT_CID`, `BT_ATT_PSM`, `BT_ATT_EATT_PSM`, `BT_ATT_DEFAULT_LE_MTU`, `BT_ATT_MAX_LE_MTU`.

### `sources/base-system/bluez/src/shared/att.c`

- Status: `OK`
- Core shared ATT bearer engine for BlueZ. It manages ATT channels (fixed and EATT), queues outgoing operations, enforces request/indication sequencing, performs timeout handling, dispatches incoming PDUs to registered...
- - Core objects:

### `sources/base-system/bluez/src/shared/att.h`

- Status: `OK`
- Public ATT engine API for BlueZ shared users. Declares bearer lifecycle, send/cancel operations, handler registration, disconnect/MTU callbacks, security controls, and signing key hooks.
- - Debug levels: `BT_ATT_DEBUG`, `BT_ATT_DEBUG_VERBOSE`, `BT_ATT_DEBUG_HEXDUMP`.

### `sources/base-system/bluez/src/shared/bap-debug.c`

- Status: `OK`
- Implements LE Audio BAP LTV debug decoders for capabilities, codec configuration, and metadata. Converts raw LTV blobs into readable text via shared util debug callbacks.
- - Decoder entry points:

### `sources/base-system/bluez/src/shared/bap-debug.h`

- Status: `OK`
- Declares public BAP debug decode helpers for LTV-formatted capability/config/metadata payloads.
- - `bt_bap_debug_caps(void *data, size_t len, util_debug_func_t func, void *user_data)`

### `sources/base-system/bluez/src/shared/bap-defs.h`

- Status: `OK`
- Shared foundational data definitions for BlueZ BAP (Basic Audio Profile): role bitmasks, stream state constants, codec ID struct, LTV struct, and QoS data models for unicast/broadcast.
- - Role bits: `BT_BAP_SINK`, `BT_BAP_SOURCE`, broadcast role flags.

### `sources/base-system/bluez/src/shared/bap.c`

- Status: `OK`
- Implements BlueZ shared-layer Bluetooth Audio Profile (BAP) runtime for both unicast and broadcast audio: PACS/ASCS GATT database construction, remote discovery/attach, stream lifecycle, ASE control point request/resp...
- - Core structs: `bt_bap`, `bt_bap_db`, `bt_bap_pac`, `bt_bap_stream`, `bt_bap_endpoint`, `bt_bap_req`.

### `sources/base-system/bluez/src/shared/bap.h`

- Status: `OK`
- Declares the shared BAP API used by BlueZ components to register capabilities, manage sessions and streams, track state changes, parse broadcast BASE data, and map BAP QoS to ISO QoS.
- - Opaque types: `bt_bap`, `bt_bap_pac`, `bt_bap_stream`.

### `sources/base-system/bluez/src/shared/bass.c`

- Status: `OK`
- Implements Broadcast Audio Scan Service (BASS) shared logic: local DB creation, Broadcast Audio Scan Control Point (CP) handling, Broadcast Receive State parsing/serialization, source tracking, and callback notificati...
- - Core structs: `bt_bass`, `bt_bass_db`, `bt_bcast_src`, `bt_bass_subgroup_data`.

### `sources/base-system/bluez/src/shared/bass.h`

- Status: `OK`
- Declares BASS constants, command payload layouts, state/error enums, callback types, and the public BASS session/control API.
- - Limits and lengths:

### `sources/base-system/bluez/src/shared/battery.c`

- Status: `OK`
- Implements a small battery smoothing/filter helper that stores recent charge samples and returns either raw percentage or averaged value when oscillation is detected.
- - `struct bt_battery`:

### `sources/base-system/bluez/src/shared/battery.h`

- Status: `OK`
- Declares the minimal battery filtering API and its fixed algorithm constants.
- - Constants:

### `sources/base-system/bluez/src/shared/btp.c`

- Status: `OK`
- Implements a Unix-domain-socket BTP transport client with handler registration, framed message RX/TX, queued writes, and disconnect callback plumbing.
- - `BTP_MTU` = 512 byte IO buffer.

### `sources/base-system/bluez/src/shared/btp.h`

- Status: `OK`
- Defines Bluetooth Tester Protocol (BTP) wire structures, service/opcode/event constants, and the public transport API consumed by `btp.c` users.
- - Generic framing:

### `sources/base-system/bluez/src/shared/btsnoop.c`

- Status: `OK`
- Implements BTSnoop log file read/write utilities for HCI and monitor streams, including optional Apple PacketLogger parsing and rotating output files.
- - `struct btsnoop`: runtime state (`fd`, format, rotation counters, PKLG flags, abort state).

### `sources/base-system/bluez/src/shared/btsnoop.h`

- Status: `OK`
- Declares BTSnoop public interface, on-disk/monitor opcode constants, bus/type enums, and helper structs used when handling snoop packet metadata.
- - Format IDs: `BTSNOOP_FORMAT_*` (`HCI`, `UART`, `MONITOR`, `SIMULATOR`, etc.).

### `sources/base-system/bluez/src/shared/ccp.c`

- Status: `OK`
- Implements BlueZ Call Control Profile (CCP) client/server scaffolding around Generic Telephone Bearer Service (GTBS) characteristics, including local DB registration and remote notification attachment.
- - Core objects: `bt_ccp`, `bt_ccp_db`, `bt_ccs`, pending read state (`bt_ccp_pending`).

### `sources/base-system/bluez/src/shared/ccp.h`

- Status: `OK`
- Defines public CCP API for creating/attaching CCP sessions, debugging hooks, event callback registration, and user-data plumbing.
- - Opaque types: `bt_ccp`, `bt_ccp_db`, `bt_ccp_session_info`.

### `sources/base-system/bluez/src/shared/crypto.c`

- Status: `OK`
- Implements Bluetooth security cryptographic primitives (AES-based SMP/CSIP functions, ATT signature, GATT hash) via Linux AF_ALG plus `/dev/urandom` entropy.
- - Singleton context: `struct bt_crypto` with `ecb_aes`, `cmac_aes`, `urandom` fds.

### `sources/base-system/bluez/src/shared/crypto.h`

- Status: `OK`
- Declares BlueZ crypto utility API covering random bytes, SMP cryptographic functions, ATT signing verification, GATT hash, and CSIP SIRK/RSI helpers.
- - Opaque context: `struct bt_crypto`.

### `sources/base-system/bluez/src/shared/csip.c`

- Status: `OK`
- Implements Coordinated Set Identification Profile (CSIP) session logic and CSIS GATT service handling for both local publication and remote discovery/read.
- - Primary structures: `bt_csip`, `bt_csip_db`, `bt_csis`, `csis_sirk`, callback registries.

### `sources/base-system/bluez/src/shared/csip.h`

- Status: `OK`
- Declares CSIP session API, callback contracts, SIRK encryption/type controls, and registration hooks for attached/detached and ready notifications.
- - Opaque `bt_csip` plus SIRK type enum (`BT_CSIP_SIRK_ENCRYPT`, `BT_CSIP_SIRK_CLEARTEXT`).

### `sources/base-system/bluez/src/shared/ecc.c`

- Status: `OK`
- Provides standalone P-256 ECC arithmetic and ECDH/keygen routines used by Bluetooth security flows.
- - Curve constants: `curve_p`, `curve_g`, `curve_n`, `curve_b` (NIST P-256 domain).

### `sources/base-system/bluez/src/shared/ecc.h`

- Status: `OK`
- Defines public API for ECC key generation, public key validation, and ECDH shared secret derivation on 256-bit keys.
- - `ecc_make_public_key(private[32], public[64])`

### `sources/base-system/bluez/src/shared/gap.c`

- Status: `OK`
- Implements lightweight GAP management helper around BlueZ mgmt socket APIs, tracking controller readiness and local/peer identity key material.
- - `struct bt_gap`: holds mgmt handle/version/revision, readiness callback, static addr/local IRK/peer IRK queue.

### `sources/base-system/bluez/src/shared/gap.h`

- Status: `OK`
- Declares GAP helper API for creating controller-scoped context, readiness callback registration, and identity key/address setters.
- - Address type constants: `BT_GAP_ADDR_TYPE_BREDR`, `LE_PUBLIC`, `LE_RANDOM`.

### `sources/base-system/bluez/src/shared/gatt-client.c`

- Status: `OK`
- Implements full-featured BlueZ shared GATT client engine: discovery, caching, MTU exchange, notification registration, read/write operations (including long/reliable writes), service-changed handling, and DB out-of-sy...
- - Core state: `struct bt_gatt_client` with ATT linkage, discovery flags, callback queues, clone tracking, pending requests, notify tracking, and service-changed queues.

### `sources/base-system/bluez/src/shared/gatt-client.h`

- Status: `OK`
- Defines public asynchronous API for BlueZ shared GATT client lifecycle, readiness, discovery-state hooks, reads/writes, notification registration, security, and idle callbacks.
- - Opaque `bt_gatt_client` and callback typedefs for ready/read/write/notify/service-changed/debug.

### `sources/base-system/bluez/src/shared/gatt-db.c`

- Status: `OK`
- Implements BlueZ's in-memory GATT database model (services, characteristics, descriptors, includes), attribute access dispatch, service lifecycle notifications, and database hash generation for GATT caching/change det...
- - Core structs: `gatt_db`, `gatt_db_service`, `gatt_db_attribute`, `pending_read`, `pending_write`, `gatt_db_ccc`.

### `sources/base-system/bluez/src/shared/gatt-db.h`

- Status: `OK`
- Public API contract for the shared GATT database engine: DB lifecycle, service/attribute construction, lookup/iteration, async attribute I/O completion, notifications, CCC plumbing, and authorization hooks.
- - Opaque types: `struct gatt_db`, `struct gatt_db_attribute`.

### `sources/base-system/bluez/src/shared/gatt-helpers.c`

- Status: `OK`
- Implements client-side GATT procedure helpers on top of ATT: MTU exchange, primary/secondary/included service discovery, characteristic/descriptor discovery, and generic Read By Type scans with result collation/iterat...
- - Result container: `bt_gatt_result` linked list with `opcode`, `data_len`, and PDU payload copies.

### `sources/base-system/bluez/src/shared/gatt-helpers.h`

- Status: `OK`
- Declares client-side GATT helper interfaces: result iterators/counting utilities, request lifecycle controls, MTU exchange helper, and discovery/read procedures.
- - Opaque `bt_gatt_result` and `bt_gatt_request`.

### `sources/base-system/bluez/src/shared/gatt-server.c`

- Status: `OK`
- Implements ATT server behavior over a `gatt_db`: parses incoming ATT requests, checks permissions/security, performs DB reads/writes (including async callbacks), and emits responses/errors/notifications/indications.
- - Core object: `bt_gatt_server` with registered ATT handler IDs and prep-write queue.

### `sources/base-system/bluez/src/shared/gatt-server.h`

- Status: `OK`
- Public API for constructing and controlling a BlueZ local GATT server instance bound to `gatt_db` and `bt_att`.
- - Constructor: `bt_gatt_server_new(db, att, mtu, min_enc_size)`.

### `sources/base-system/bluez/src/shared/gmap.c`

- Status: `OK`
- Implements Generic Media Access Profile (GMAP/GMAS) helper object for BlueZ: supports client-side attachment/readout of remote GMAS characteristics and server-side creation/publication of local GMAS service data in a...
- - Core structs: `bt_gmap`, `bt_gmas_db`, `bt_gmas_attr`.

### `sources/base-system/bluez/src/shared/gmap.h`

- Status: `OK`
- Declares GMAP role/feature bit definitions and API for creating/attaching/finding GMAP objects and reading/updating role/feature state.
- - Role bits: `BT_GMAP_ROLE_*`, `BT_GMAP_ROLE_MASK`.

### `sources/base-system/bluez/src/shared/hci-crypto.c`

- Status: `OK`
- Provides asynchronous LE crypto helper primitives implemented through HCI commands (`LE Encrypt`, `LE Rand`) and callback adaptation.
- - Internal context: `crypto_data { size, callback, user_data }`.

### `sources/base-system/bluez/src/shared/hci-crypto.h`

- Status: `OK`
- Declares callback-based LE crypto helper APIs layered over `bt_hci`.
- - Callback type: `bt_hci_crypto_func_t(const void *data, uint8_t size, void *user_data)`.

### `sources/base-system/bluez/src/shared/hci.c`

- Status: `OK`
- Implements BlueZ shared HCI transport abstraction: command/data send queues, event dispatch, callback registration, request cancellation/flush, socket setup (user/raw channels), and raw-socket event BPF filtering.
- - Core object: `bt_hci` with queues `cmd_queue`, `rsp_queue`, `evt_list`, `subevt_list`, `data_queue`.

### `sources/base-system/bluez/src/shared/hci.h`

- Status: `OK`
- Public interface for shared HCI transport object lifecycle, command/data transmission, event/subevent subscriptions, cancellation/flush, and basic connection-handle lookup.
- - Constructors: `bt_hci_new(fd)`, `bt_hci_new_user_channel(index)`, `bt_hci_new_raw_device(index)`.

### `sources/base-system/bluez/src/shared/hfp.c`

- Status: `OK`
- Implements Hands-Free Profile shared logic for both roles:
- - Gateway side (`hfp_gw_*`): parse incoming AT commands, dispatch registered handlers, send result/info/error lines.

### `sources/base-system/bluez/src/shared/hfp.h`

- Status: `OK`
- Declares HFP shared constants, enums, parser helpers, GW/HF object APIs, callback interfaces, session registration, and call-control helpers.
- - Feature masks: `HFP_HF_FEAT_*`, `HFP_AG_FEAT_*`.

### `sources/base-system/bluez/src/shared/io-ell.c`

- Status: `OK`
- ELL-backed implementation of the shared `io` abstraction (`struct io`) used by BlueZ modules for fd I/O, watch handlers, and lifecycle cleanup.
- - `struct io`: wraps `struct l_io *l_io` plus read/write/disconnect watch slots.

### `sources/base-system/bluez/src/shared/io-glib.c`

- Status: `OK`
- GLib-backed `io` abstraction with optional special error-watch source for sockets with noisy `MSG_ERRQUEUE` activity.
- - `IO_ERR_WATCH_RATELIMIT`: 500ms backoff when only `POLLERR` without `SO_ERROR`.

### `sources/base-system/bluez/src/shared/io-mainloop.c`

- Status: `OK`
- `io` implementation on top of BlueZ internal epoll mainloop (`mainloop_add_fd/modify_fd/remove_fd`).
- - `struct io`: plain fd + epoll event mask + three callback sets.

### `sources/base-system/bluez/src/shared/io.h`

- Status: `OK`
- Shared backend-agnostic I/O abstraction contract for BlueZ components.
- - Types: `io_callback_func_t`, `io_destroy_func_t`, `io_glib_err_func_t`.

### `sources/base-system/bluez/src/shared/lc3.h`

- Status: `OK`
- Large macro catalog for LC3 codec capability/configuration/QoS presets used in LE Audio BAP setup.
- - Codec identifiers and LTV types: `LC3_ID`, `LC3_FREQ`, `LC3_DURATION`, `LC3_FRAME_LEN`, etc.

### `sources/base-system/bluez/src/shared/log.c`

- Status: `OK`
- Sends structured log messages over Bluetooth HCI logging channel (`HCI_CHANNEL_LOGGING`) for btmon/diagnostic consumers.
- - Packet headers: `struct log_hdr`, `struct log_l2cap_hdr`.

### `sources/base-system/bluez/src/shared/log.h`

- Status: `OK`
- Public declarations for shared Bluetooth logging transport helpers.
- - `bt_log_open`, `bt_log_sendmsg`, `bt_log_vprintf`, `bt_log_printf`, `bt_log_close`.

### `sources/base-system/bluez/src/shared/mainloop-ell.c`

- Status: `OK`
- Mainloop adapter that delegates run/quit/signal operations to ELL `l_main_*`.
- - State: `is_initialized`, `exit_status`, `sig_func` workaround callback.

### `sources/base-system/bluez/src/shared/mainloop-glib.c`

- Status: `OK`
- GLib-loop adapter for basic run/quit/exit and systemd notify integration.
- - `static GMainLoop *main_loop` and `exit_status`.

### `sources/base-system/bluez/src/shared/mainloop-notify.c`

- Status: `OK`
- Systemd notification and signalfd helper layer for BlueZ mainloop runtime.
- - `mainloop_notify_init`: connects to `NOTIFY_SOCKET`, sets watchdog timer from `WATCHDOG_USEC`.

### `sources/base-system/bluez/src/shared/mainloop-notify.h`

- Status: `OK`
- Small declaration header for mainloop notify lifecycle hooks.
- - `mainloop_notify_init()`

### `sources/base-system/bluez/src/shared/mainloop.c`

- Status: `OK`
- Core epoll-based BlueZ mainloop implementation with fd event dispatch and timerfd-backed timeouts.
- - Globals: `epoll_fd`, `epoll_terminate`, `exit_status`.

### `sources/base-system/bluez/src/shared/mainloop.h`

- Status: `OK`
- Public interface for BlueZ mainloop operations (lifecycle, fd watch, timeout, signal, sd_notify).
- - Callback types: `mainloop_event_func`, `mainloop_timeout_func`, `mainloop_signal_func`, `mainloop_destroy_func`.

### `sources/base-system/bluez/src/shared/mcp.c`

- Status: `OK`
- Combined implementation of Media Control Server (MCS) and Media Control Client (MCP) over GATT for LE Audio media control profiles.
- - Server-side state: `struct bt_mcs`, `struct bt_mcs_db`, per-ATT `struct bt_mcs_session`.

### `sources/base-system/bluez/src/shared/mcp.h`

- Status: `OK`
- Public API for MCP client and MCS server operations/callback contracts.
- - Client callback sets: `bt_mcp_callback`, `bt_mcp_listener_callback`.

### `sources/base-system/bluez/src/shared/mcs.h`

- Status: `OK`
- Constant and wire-structure definitions for Media Control Service protocol semantics.
- - `struct bt_mcs_cp_rsp` control point response payload.

### `sources/base-system/bluez/src/shared/mgmt.c`

- Status: `OK`
- BlueZ Management socket transaction engine: command send/reply queues, timeout handling, event dispatch, notifier registration, and TLV helpers.
- - `struct mgmt`: fd, io wrapper, request/reply/pending/notify queues, MTU, debug hooks.

### `sources/base-system/bluez/src/shared/mgmt.h`

- Status: `OK`
- Public API for BlueZ mgmt socket abstraction including request/notify registration and TLV utilities.
- - Constructors/refcount: `mgmt_new`, `mgmt_new_default`, `mgmt_ref`, `mgmt_unref`.

### `sources/base-system/bluez/src/shared/micp.c`

- Status: `OK`
- Implements Microphone Control Profile behavior around MICS GATT service: local attribute server pieces plus remote client attach/read/notify flow.
- - Core structs: `bt_micp`, `bt_mics`, `bt_micp_db`, pending/notify/ready callback structs.

### `sources/base-system/bluez/src/shared/micp.h`

- Status: `OK`
- Public declarations and key struct layouts for Microphone Control Profile module.
- - Exposed objects: `bt_micp`, `bt_mics`, `bt_micp_db`.

### `sources/base-system/bluez/src/shared/pcap.c`

- Status: `OK`
- Minimal PCAP reader utility for BlueZ capture playback/analysis paths, including PPI parsing support.
- - File/global headers: `pcap_hdr`, `pcap_pkt`, `pcap_ppi`.

### `sources/base-system/bluez/src/shared/pcap.h`

- Status: `OK`
- Public interface/constants for shared PCAP reader helper.
- - Link-type constants: `PCAP_TYPE_USER0`, `PCAP_TYPE_PPI`, `PCAP_TYPE_BLUETOOTH_LE_LL`.

### `sources/base-system/bluez/src/shared/queue.c`

- Status: `OK`
- Simple singly-linked queue/list utility with refcounted container, traversal, search, and conditional removal helpers.
- - Container: `struct queue` (`head`, `tail`, `entries`, atomic `ref_count`).

### `sources/base-system/bluez/src/shared/queue.h`

- Status: `OK`
- Queue API declarations and entry node definition for BlueZ shared linked-list queue.
- - Opaque `struct queue` plus public `struct queue_entry { data, next }` for iteration.

### `sources/base-system/bluez/src/shared/rap.c`

- Status: `OK`
- Ranging Profile (RAP/RAS) implementation: GATT RAS service registration plus Channel Sounding HCI event ingestion and segmentation into RAS characteristic notifications.
- - Protocol structs: segmentation/ranging/subevent headers, `cs_procedure_data`, `cstracker`, `ras`.

### `sources/base-system/bluez/src/shared/rap.h`

- Status: `OK`
- Public RAP/RAS API and Channel Sounding event structure definitions.
- - CS role/mode constants and max bounds (`CS_MAX_ANT_PATHS`, `CS_MAX_STEPS`, etc.).

### `sources/base-system/bluez/src/shared/ringbuf.c`

- Status: `OK`
- Implements a power-of-two circular buffer used for buffered FD I/O and formatted writes in BlueZ shared utilities.
- - `struct ringbuf { buffer, size, in, out, in_tracing, in_data }` tracks logical producer/consumer offsets.

### `sources/base-system/bluez/src/shared/ringbuf.h`

- Status: `OK`
- Public API for a generic ring buffer abstraction used by shared BlueZ components.
- - Opaque type: `struct ringbuf`.

### `sources/base-system/bluez/src/shared/shell.c`

- Status: `OK`
- Implements BlueZ interactive/non-interactive command shell framework: menu dispatch, readline completion, script execution, prompt management, command queueing, and process lifecycle.
- - Global runtime state: static `data` struct (mode, argv, menu, queue, prompts, envs, inputs, timeout, monitor).

### `sources/base-system/bluez/src/shared/shell.h`

- Status: `OK`
- Declares the reusable shell framework interface used by BlueZ command-line programs.
- - Menu model: `struct bt_shell_menu`, `struct bt_shell_menu_entry`.

### `sources/base-system/bluez/src/shared/tester.c`

- Status: `OK`
- Provides a lightweight asynchronous test harness for BlueZ: staged test lifecycle, timeout handling, progress/reporting, monitor logging, and deterministic IO simulation.
- - `struct test_case` tracks callbacks for `pre_setup/setup/test/teardown/post_teardown`, result, timing, timeout IDs, and optional scripted I/O.

### `sources/base-system/bluez/src/shared/tester.h`

- Status: `OK`
- Public interface for the BlueZ shared test harness.
- - Convenience byte macros: `data(...)`, `IOV_DATA(...)`, `IOV_NULL` for compact expected packet definitions.

### `sources/base-system/bluez/src/shared/timeout-ell.c`

- Status: `OK`
- Implements timeout abstraction (`timeout.h`) using Embedded Linux Library (ELL) timers.
- - Global `timeout_q` tracks active `struct l_timeout *` to avoid ID collisions.

- ... 14 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
