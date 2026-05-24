# Folder Research: sources/base-system/bluez/unit

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 50
- Recursive files: 50
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/unit/avctp.c`

- Status: `OK`
- Implements BlueZ AVCTP transport/session engine used by AVRCP layers, including control channel, optional browsing channel, request queueing, transaction matching, and passthrough-to-uinput key handling.
- - Core structs: `avctp`, `avctp_channel`, `avctp_pending_req`, `avctp_control_req`, `avctp_browsing_req`.

### `sources/base-system/bluez/unit/avctp.h`

- Status: `OK`
- Public AVCTP interface definition: packet-related constants, AV/C opcode/key constants, callback typedefs, and APIs for session creation, handler registration, and AV/C vendor/passthrough messaging.
- - Transport constants: `AVCTP_CONTROL_PSM` (23), `AVCTP_BROWSING_PSM` (27), header lengths and payload offsets.

### `sources/base-system/bluez/unit/avdtp.c`

- Status: `OK`
- Implements full AVDTP signaling/session state machine: discovery, capability exchange, stream lifecycle (configure/open/start/suspend/close/abort), packet fragmentation/reassembly, request queueing, timeout handling,...
- - Signal IDs/constants: `AVDTP_DISCOVER`, `AVDTP_SET_CONFIGURATION`, `AVDTP_START`, etc.

### `sources/base-system/bluez/unit/avdtp.h`

- Status: `OK`
- Public AVDTP contract: protocol constants, capability structures, SEP/stream/session callback interfaces, and API for session control and SEP management.
- - Core categories and errors (`AVDTP_MEDIA_CODEC`, `AVDTP_DELAY_REPORTING`, `AVDTP_BAD_STATE`, etc.).

### `sources/base-system/bluez/unit/avrcp-lib.c`

- Status: `OK`
- Implements AVRCP protocol library on top of AVCTP: inbound PDU dispatch for target role, outbound controller requests, response parsing, browsing channel support, notification handling, and response builders for HAL/p...
- - Wire structures for virtually all AVRCP PDUs (`avrcp_header`, `avrcp_browsing_header`, request/response structs).

### `sources/base-system/bluez/unit/avrcp-lib.h`

- Status: `OK`
- AVRCP library public header: command/event/status constants, callback interface structures for target/controller behavior, and exported request/response APIs for AVRCP control and browsing features.
- - PDU IDs for control + browsing (`AVRCP_GET_CAPABILITIES`, `AVRCP_SET_BROWSED_PLAYER`, `AVRCP_SEARCH`, etc.).

### `sources/base-system/bluez/unit/avrcp.c`

- Status: `OK`
- Implements BlueZ Android HAL-facing AVRCP service bridge: device/session lifecycle, SDP discovery/record registration, incoming AVCTP accept/connect flows, and mapping between HAL IPC commands/events and `avrcp-lib` A...
- - Global service state: `devices` list, `server` listen channel, `record_tg_id`, `record_ct_id`, `hal_ipc`.

### `sources/base-system/bluez/unit/avrcp.h`

- Status: `OK`
- Minimal public declaration header for unit-local AVRCP service bridge registration and device connect/disconnect controls.
- - `bt_avrcp_register(struct ipc *ipc, const bdaddr_t *addr, uint8_t mode)`

### `sources/base-system/bluez/unit/btd.c`

- Status: `OK`
- Test-only stub replacement for daemon `main.c` dependencies so unit targets can link without full daemon runtime.
- - Defines global `struct btd_opts btd_opts`.

### `sources/base-system/bluez/unit/test-avctp.c`

- Status: `OK`
- Implements AVCTP unit/integration-style tests using socketpair-backed sessions and GLib tester framework to validate non-fragmented message handling and basic command/response paths.
- - Test context: `struct context` with `avctp` session, side-channel fd, source/process IDs, and scripted PDU list.

### `sources/base-system/bluez/unit/test-avdtp.c`

- Status: `OK`
- Unit/integration-style protocol test harness for BlueZ AVDTP signaling. It emulates both initiator (client) and acceptor (server) behavior over a local `socketpair`, then verifies exact PDU byte sequences and state-ma...
- - `struct test_pdu`, `struct test_data`: per-test scripted packet sequence.

### `sources/base-system/bluez/unit/test-avrcp.c`

- Status: `OK`
- Comprehensive AVRCP control+browsing protocol test driver. It scripts PDU exchanges for both CT/TG roles and verifies command handling, metadata/browsing semantics, notification behavior, pass-through commands, and co...
- - `struct test_pdu` supports flags: `fragmented`, `continuing`, `browse`.

### `sources/base-system/bluez/unit/test-bap.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bluez/unit/test-bap.c`

### `sources/base-system/bluez/unit/test-bass.c`

- Status: `OK`
- BASS (Broadcast Audio Scan Service) ATT/GATT server-side protocol tests. The file validates service/characteristic discovery behavior and control-point error handling against scripted ATT request/response streams.
- - `struct test_data`: stores ATT script (`iov`, `iovcnt`) and runtime objects (`db`, `bass`, `server`, CCC state queue).

### `sources/base-system/bluez/unit/test-battery.c`

- Status: `OK`
- Unit tests for `bt_battery_charge()` smoothing/filtering behavior over charge-report sequences, including monotonic trends, fluctuation handling, anomalies, and coarse device reporting steps.
- - `DATA_SIZE` = 10 sample points per scenario.

### `sources/base-system/bluez/unit/test-crc.c`

- Status: `OK`
- Validates Bluetooth CRC24 helpers by checking known packet trailers and reverse-calculated presets.
- - `struct crc_data` = packet bytes + size + optional `crc_init` preset.

### `sources/base-system/bluez/unit/test-crypto.c`

- Status: `OK`
- Cryptographic test suite for BlueZ shared crypto primitives: key derivation (`h6`), ATT signing/verification, GATT DB hash, and SI-related helpers (`sef`, `sih`).
- - Global crypto handle: `static struct bt_crypto *crypto`.

### `sources/base-system/bluez/unit/test-ecc.c`

- Status: `OK`
- ECDH/ECC validation for BlueZ shared ECC implementation: randomized key-pair consistency, known sample vectors, self-key sample, and invalid public-key behavior.
- - `PAIR_COUNT` = 200 random pair checks in `test_multi`.

### `sources/base-system/bluez/unit/test-eir.c`

- Status: `OK`
- Parser validation for EIR/AD payload decoding. Uses many real-world advertisement records to verify flags, local name extraction (including malformed/legacy encodings), tx power, UUID lists, manufacturer data, and ser...
- - `struct test_data`: fixture input + expected parse results.

### `sources/base-system/bluez/unit/test-gatt.c`

- Status: `OK`
- Large-scale BlueZ GATT qualification/regression suite covering ATT/GATT client and server procedures: service/characteristic/descriptor discovery, reads (single/long/multiple/by-type), writes (request/command/signed/l...
- - Core harness abstractions:

### `sources/base-system/bluez/unit/test-gattrib.c`

- Status: `OK`
- Behavioral unit tests for legacy `GAttrib` ATT wrapper API: refcount lifecycle, channel access, request/response send flow, cancellation semantics, registration filtering, and MTU buffer resizing.
- - `DEFAULT_MTU` set to `23`; transport emulated with `socketpair(AF_UNIX, SOCK_SEQPACKET)`.

### `sources/base-system/bluez/unit/test-gdbus-client.c`

- Status: `OK`
- End-to-end unit coverage for BlueZ `GDBusClient`/`GDBusProxy` behaviors on a private session bus: service connect/disconnect, property retrieval across multiple DBus types, property set/changed ordering, proxy removal...
- - Bus/service constants: `SERVICE_NAME`, `SERVICE_NAME1`, `SERVICE_PATH`.

### `sources/base-system/bluez/unit/test-gmap.c`

- Status: `OK`
- Bluetooth GMAP (Gaming Audio) conformance-style test suite for both client and server behaviors, validating role/features characteristic discovery and read semantics, including RFU-bit tolerance and role transition ed...
- - Test configuration model:

### `sources/base-system/bluez/unit/test-gobex-apparam.c`

- Status: `OK`
- Unit tests for OBEX application-parameter TLV parsing/serialization (`GObexApparam`), covering scalar widths, strings, raw bytes, multi-field bundles, and malformed TLV rejection.
- - Tag constants: `TAG_U8`, `TAG_U16`, `TAG_U32`, `TAG_U64`, `TAG_STRING`, `TAG_BYTES`.

### `sources/base-system/bluez/unit/test-gobex-header.c`

- Status: `OK`
- Comprehensive unit suite for OBEX header handling (`GObexHeader`), validating round-trip encode/decode behavior for integer, bytes, Unicode, and application-parameter headers, including malformed-length rejection.
- - Canonical header fixtures: `hdr_connid`, `hdr_name_*`, `hdr_body`, `hdr_actionid`, `hdr_apparam`.

### `sources/base-system/bluez/unit/test-gobex-packet.c`

- Status: `OK`
- Unit-test coverage for OBEX packet encode/decode primitives (`GObexPacket`) including packet creation, header extraction, on-demand body generation, error propagation, and varargs packet construction.
- - Static packet fixtures: `pkt_connect`, `pkt_put_action`, `pkt_put_body`, `pkt_put_long`, `pkt_nval_len`.

### `sources/base-system/bluez/unit/test-gobex-transfer.c`

- Status: `OK`
- Unit/integration-style GLib tests for OBEX transfer flows in BlueZ `gobex`: PUT/GET request and response paths, stream vs packet transport behavior, SRM/SRMP negotiation, suspend/resume, cancellation (`ABORT`), and co...
- - Core packet fixtures: `put_req_*`, `put_rsp_*`, `get_req_*`, `get_rsp_*`, `conn_*`, `abort_req`, `unavailable_rsp`.

### `sources/base-system/bluez/unit/test-gobex.c`

- Status: `OK`
- Comprehensive unit tests for generic OBEX client/session behavior (not transfer-body centric): connect/disconnect, request sending/response parsing, timeout handling, cancellation, on-demand body production, auth chal...
- - Packet fixtures: `pkt_connect_*`, `pkt_disconnect_*`, `pkt_unauth_rsp`, `pkt_auth_req`, setpath/mkdir/delete/copy/move fixtures, malformed packet fixtures (`pkt_nval_*`).

### `sources/base-system/bluez/unit/test-hfp.c`

- Status: `OK`
- Large protocol test harness for BlueZ HFP gateway (`hfp_gw`) and hands-free (`hfp_hf`) shared stack. Covers parser correctness, fragmented AT line handling, unsolicited indications, response/result parsing, and extens...
- - Harness structs: `context`, `test_pdu`, `test_data`, `session`.

### `sources/base-system/bluez/unit/test-hog.c`

- Status: `OK`
- ATT/GATT scripted tests for HID over GATT (`hog-lib`) discovery/report paths. Exercises profile attach and expected request/response sequences for multiple HOG qualification scenarios.
- - Harness structs: `test_pdu`, `test_data`, `context`.

### `sources/base-system/bluez/unit/test-lib.c`

- Status: `OK`
- Library-level correctness tests for shared utility/network-endian helpers and SDP record parsing behavior (`sdp_*` accessors) across valid, missing-data, and malformed-DTD cases.
- - Endianness checks: `test_ntoh64`, `test_hton64` compare BlueZ helpers with platform conversion macros.

### `sources/base-system/bluez/unit/test-mcp.c`

- Status: `OK`
- End-to-end scripted tests for Media Control Profile/Service (MCP/MCS/GMCS) in both client and server roles. Includes discovery/setup exchange scripts, characteristic behavior checks, control-point procedures, BlueZ-sp...
- - Central config/harness:

### `sources/base-system/bluez/unit/test-mesh-crypto.c`

- Status: `OK`
- Standalone crypto-validation harness for BlueZ Mesh sample vectors. It directly includes `mesh/crypto.c` and verifies key derivation, packet encryption/decryption, beacon generation, and proxy identity beacon calculat...
- - `struct mesh_crypto_test`: very large vector container (keys, nonces, MICs, packets, flags, addressing, segmentation metadata).

### `sources/base-system/bluez/unit/test-mgmt.c`

- Status: `OK`
- Unit test for BlueZ shared management (`mgmt`) client behavior using a local socketpair-backed fake controller endpoint. Validates command send/response flow, event registration, unregister logic, and object destructi...
- - `struct context`: owns `GMainLoop`, fd, `struct mgmt *`, server source, action handlers.

### `sources/base-system/bluez/unit/test-micp.c`

- Status: `OK`
- Covers Microphone Control Service (MICS, server side) and Microphone Control Profile (MICP, client side) ATT/GATT procedures using scripted ATT frame exchanges.
- - Data carriers: `struct test_data_mics`, `struct test_data_micp`, `struct ccc_state`, `struct notify`.

### `sources/base-system/bluez/unit/test-midi.c`

- Status: `OK`
- Validates bidirectional conversion between BLE MIDI packet streams and ALSA sequencer events, including SysEx chunking/splitting behavior.
- - Core structs: `ble_midi_packet`, `midi_read_test`, `midi_write_test`.

### `sources/base-system/bluez/unit/test-profile.c`

- Status: `OK`
- Tests sorting behavior for BlueZ profile lists (`btd_profile_sort_list`) under priority ordering, after-service dependencies, cycle handling, and randomized fuzz shuffles.
- - `struct test_config`/`struct test_data` describe fixture sets.

### `sources/base-system/bluez/unit/test-queue.c`

- Status: `OK`
- Regression tests for shared queue container behavior: push/pop order, foreach mutation safety, removal semantics, and insertion after a node.
- - Core tests: `test_basic`, `test_foreach_destroy`, `test_foreach_remove`, `test_foreach_remove_all`, `test_foreach_remove_backward`, `test_destroy_remove`, `test_push_after`, `test_remove_all`.

### `sources/base-system/bluez/unit/test-rap.c`

- Status: `OK`
- Unit tests for Ranging Service (RAS)/RAP server-side ATT behavior, including service/characteristic discovery, CCCD configuration rules, and notification triggering via injected fake CS HCI subevents.
- - State: `test_data_ras` holds db/server/client, CCC map, scripted iov list, RAP registration id, and retained `bt_rap *` for injection callback.

### `sources/base-system/bluez/unit/test-ringbuf.c`

- Status: `OK`
- Verifies ring buffer sizing/alignment invariants and basic formatted-write/read/drain behavior of `src/shared/ringbuf`.
- - Helper power-of-two functions: `nlpo2`, `fls`, `align_power2` cross-checked in `test_power2` for values 1..999999.

### `sources/base-system/bluez/unit/test-sdp.c`

- Status: `OK`
- Comprehensive SDP server protocol test harness validating Service Search, Service Attribute, Service Search Attribute, browse flows, continuation-state handling, and SDP Data Element extraction.
- - PDU fixture model: `struct sdp_pdu` + macros `raw_pdu`, `raw_pdu_cont`.

### `sources/base-system/bluez/unit/test-tester.c`

- Status: `OK`
- Self-test for shared tester infrastructure and I/O helpers (`tester_setup_io`, `tester_io_send`, read handler flow).
- - `test_basic`: trivial pass path.

### `sources/base-system/bluez/unit/test-textfile.c`

- Status: `OK`
- Validates legacy key/value textfile helpers (`textfile_put/get/del/foreach`) against file-size and mutation scenarios on a temporary file.
- - Target file constant: `test_pathname = "/tmp/textfile"`.

### `sources/base-system/bluez/unit/test-tmap.c`

- Status: `OK`
- `test-tmap.c` is a BlueZ unit/integration-style ATT script test for the Telephony and Media Audio Profile (TMAP). It validates both TMAP server behavior (`bt_tmap_add_db`) and client behavior (`bt_tmap_attach`) agains...
- - `struct test_config { role, old_role }`: per-test role setup, including re-add flow (`old_role -> 0 -> role`).

### `sources/base-system/bluez/unit/test-uhid.c`

- Status: `OK`
- `test-uhid.c` validates BlueZ uHID wrapper behavior (`src/shared/uhid.h`) for command emission and event handling, including optional real device creation flow when permissions permit.
- - `struct test_pdu`, `struct test_device`, `struct test_data`, `struct context`: encode expected UHID frames, optional HID device metadata, and runtime channels.

### `sources/base-system/bluez/unit/test-util.c`

- Status: `OK`
- `test-util.c` validates utility macros/helpers from `src/shared/util.h`, mainly cleanup attributes/macros and `MIN/MAX` behavior.
- - `test_cleanup_free`: verifies `_cleanup_free_` auto-free behavior across scopes and null pointers.

### `sources/base-system/bluez/unit/test-uuid.c`

- Status: `OK`
- `test-uuid.c` validates UUID parsing, formatting, comparison, compression behavior, and malformed input rejection for BlueZ UUID helpers.
- - `struct uuid_test_data`: unified test vector for string/binary/typed UUID expectations.

### `sources/base-system/bluez/unit/test-vcp.c`

- Status: `OK`
- `test-vcp.c` is a large scripted ATT/GATT test suite for VCP-related services, explicitly covering VOCS (Volume Offset Control Service) and AICS (Audio Input Control Service) server-side behavior.
- - `struct test_data`: GATT DB/server plus CCC state queue and scripted ATT frames.

### `sources/base-system/bluez/unit/util.c`

- Status: `OK`
- `unit/util.c` provides shared helper utilities for unit tests around OBEX/GLib socket-driven interactions and assertion diagnostics.
- - Error domain:

### `sources/base-system/bluez/unit/util.h`

- Status: `OK`
- `unit/util.h` defines shared test data structures, error constants, and helper prototypes consumed by OBEX-related unit tests.
- - `#define TEST_BUF_MAX 5`: fixed script slot capacity for send/recv sequences.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
