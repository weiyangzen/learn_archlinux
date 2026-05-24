# Folder Research: sources/base-system/bluez/monitor

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 52
- Recursive files: 52
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/monitor/a2dp.c`

- Status: `OK`
- `a2dp.c` is the BlueZ monitor-side parser for A2DP codec capability/configuration payloads embedded in signaling flows (typically via AVDTP handling in monitor). It decodes codec bitfields into human-readable output a...
- - `struct bit_desc`: generic bit-to-string mapping helper used by all codec tables.

### `sources/base-system/bluez/monitor/a2dp.h`

- Status: `OK`
- Header declaring monitor-facing A2DP codec decode entry points for capability and configuration payload interpretation.
- - `bool a2dp_codec_cap(uint8_t codec, uint8_t losc, struct l2cap_frame *frame);`

### `sources/base-system/bluez/monitor/analyze.c`

- Status: `OK`
- `analyze.c` performs offline statistical analysis of BTSnoop HCI traces. It reconstructs controllers/connections/channels, tracks traffic counters, estimates latency and throughput, and prints summary diagnostics per...
- - Core state models:

### `sources/base-system/bluez/monitor/analyze.h`

- Status: `OK`
- Public header for the offline trace analyzer module.
- - `void analyze_trace(const char *path);`

### `sources/base-system/bluez/monitor/att.c`

- Status: `OK`
- `att.c` is the largest ATT/GATT monitor decoder in this subtree. It parses ATT PDUs, correlates request/response flows, updates in-memory GATT DB models, and provides deep characteristic-specific decoding for many mod...
- - Request correlation and DB context:

### `sources/base-system/bluez/monitor/att.h`

- Status: `OK`
- Header declaring the monitor ATT packet decode entrypoint.
- - Includes standard fixed-width and bool headers:

### `sources/base-system/bluez/monitor/avctp.c`

- Status: `OK`
- `avctp.c` decodes AVCTP frames and AVRCP control/browsing PDUs for monitor output, translating protocol fields into readable media-control semantics.
- - `struct avctp_frame`: wraps AVCTP header/PT/PID plus mutable `l2cap_frame` cursor.

### `sources/base-system/bluez/monitor/avctp.h`

- Status: `OK`
- Header for the AVCTP monitor parser entrypoint.
- - `void avctp_packet(const struct l2cap_frame *frame);`

### `sources/base-system/bluez/monitor/avdtp.c`

- Status: `OK`
- Implements AVDTP signaling/media packet decoding for BlueZ monitor output. It parses AVDTP headers, signal identifiers, capabilities, and selected service categories, then prints structured trace lines.
- - `struct avdtp_frame`: local parse state (`hdr`, `sig_id`, embedded `l2cap_frame`).

### `sources/base-system/bluez/monitor/avdtp.h`

- Status: `OK`
- Minimal public interface for AVDTP monitor decoding.
- - `void avdtp_packet(const struct l2cap_frame *frame);`

### `sources/base-system/bluez/monitor/bnep.c`

- Status: `OK`
- Decodes BNEP (Bluetooth Network Encapsulation Protocol) packets for monitor output, including control messages, compressed headers, extension chains, and Ethernet header metadata.
- - `struct bnep_frame` with packet `type`, `extension` flag, and parse frame.

### `sources/base-system/bluez/monitor/bnep.h`

- Status: `OK`
- Declares BNEP decoder entrypoint for monitor integration.
- - `void bnep_packet(const struct l2cap_frame *frame);`

### `sources/base-system/bluez/monitor/broadcom.c`

- Status: `OK`
- Vendor-specific decoder for Broadcom HCI commands/events and LM diagnostic traces in BlueZ monitor.
- - `vendor_ocf_table[]`: Broadcom OCF metadata, command parser callbacks, expected sizes.

### `sources/base-system/bluez/monitor/broadcom.h`

- Status: `OK`
- Public declarations for Broadcom vendor decode integration.
- - Forward declarations: `struct vendor_ocf`, `struct vendor_evt`.

### `sources/base-system/bluez/monitor/bt.h`

- Status: `OK`
- Comprehensive Bluetooth protocol constants/structures header for monitor decoding. It provides packet layouts, opcodes, event IDs, and related structs for LL, LMP, HCI, L2CAP, ATT, SMP, and SDP parsing.
- - Transport packet kinds: `BT_H4_CMD_PKT`, `BT_H4_ACL_PKT`, `BT_H4_EVT_PKT`, `BT_H4_ISO_PKT`.

### `sources/base-system/bluez/monitor/control.c`

- Status: `OK`
- Primary monitor I/O orchestrator. It opens control/monitor channels, decodes management events, reads btsnoop files, handles UNIX monitor server clients, TTY/RTT sources, and optional kernel message ingestion.
- - Global state:

### `sources/base-system/bluez/monitor/control.h`

- Status: `OK`
- Public API for monitor control-plane setup and MGMT message decoding.
- - Startup/runtime functions:

### `sources/base-system/bluez/monitor/crc.c`

- Status: `OK`
- Implements CRC24 operations used by monitor low-level packet processing.
- - `crc24_bit_reverse(uint32_t value)`: bit order reversal over 24-bit domain.

### `sources/base-system/bluez/monitor/crc.h`

- Status: `OK`
- Declares CRC24 helper functions used in monitor decoding paths.
- - `uint32_t crc24_bit_reverse(uint32_t value);`

### `sources/base-system/bluez/monitor/display.c`

- Status: `OK`
- Terminal/pager presentation utility for monitor output, including color policy and pager subprocess control.
- - Globals:

### `sources/base-system/bluez/monitor/display.h`

- Status: `OK`
- Defines display primitives: color constants, formatted print macros, hexdump helpers, bitfield printing, and pager-related API declarations.
- - Color mode enum: `COLOR_AUTO`, `COLOR_ALWAYS`, `COLOR_NEVER`.

### `sources/base-system/bluez/monitor/ellisys.c`

- Status: `OK`
- Implements optional UDP injection of monitor HCI traffic into Ellisys tooling format.
- - Globals: `ellisys_fd`, `ellisys_index` (single-index gating).

### `sources/base-system/bluez/monitor/ellisys.h`

- Status: `OK`
- Declares Ellisys UDP injection control and packet forwarding APIs.
- - `ellisys_enable(server, port)`.

### `sources/base-system/bluez/monitor/emulator.h`

- Status: `OK`
- Defines monitor-facing emulator test-event command layout.
- - `#define EMU_SUBCMD_TEST_EVENT 0x00`.

### `sources/base-system/bluez/monitor/hcidump.c`

- Status: `OK`
- Fallback capture backend using legacy raw HCI sockets when monitor channel tracing is unavailable.
- - `struct hcidump_data { index, fd }`.

### `sources/base-system/bluez/monitor/hcidump.h`

- Status: `OK`
- Declares fallback tracing initializer for legacy hcidump-style capture.
- - `int hcidump_tracing(void);`

### `sources/base-system/bluez/monitor/hwdb.c`

- Status: `OK`
- Optional hardware-database lookup helper for vendor/model/company string enrichment.
- - `hwdb_get_vendor_model(modalias, &vendor, &model)`.

### `sources/base-system/bluez/monitor/hwdb.h`

- Status: `OK`
- Exposes hardware-database lookup helpers for monitor modules.
- - `bool hwdb_get_vendor_model(const char *modalias, char **vendor, char **model);`

### `sources/base-system/bluez/monitor/intel.c`

- Status: `OK`
- Large vendor-specific decoder for Intel Bluetooth controllers. It parses Intel OCF commands, legacy and TLV version responses, vendor events, and extended telemetry TLV streams.
- - Lookup table APIs:

### `sources/base-system/bluez/monitor/intel.h`

- Status: `OK`
- Public declarations for Intel vendor decoder integration.
- - Forward declarations: `struct vendor_ocf`, `struct vendor_evt`.

### `sources/base-system/bluez/monitor/jlink.c`

- Status: `OK`
- Implements optional SEGGER J-Link RTT input support for `btmon` by dynamically loading `libjlinkarm`, connecting to a target, selecting an RTT up-buffer, and reading bytes from it.
- - `jlink_so_name[]`: hardcoded shared-library search paths.

### `sources/base-system/bluez/monitor/jlink.h`

- Status: `OK`
- Public interface for J-Link/RTT monitor support used by the btmon control layer.
- - `int jlink_init(void);`

### `sources/base-system/bluez/monitor/keys.c`

- Status: `OK`
- Maintains an in-memory list of identity resolving keys (IRKs) and identity addresses so monitor decoders can resolve LE private addresses to identities.
- - `struct irk_data { key[16], addr[6], addr_type }`.

### `sources/base-system/bluez/monitor/keys.h`

- Status: `OK`
- Declares key-store lifecycle, update, and identity-resolution APIs for monitor modules.
- - Setup/teardown:

### `sources/base-system/bluez/monitor/l2cap.c`

- Status: `OK`
- Core L2CAP decoder and dispatcher for btmon. Handles ACL fragmentation/reassembly, channel state tracking, signaling command decoding (BR/EDR + LE + ECRED), AMP manager packets, SMP packets, and payload dispatch to up...
- - Channel/fragment state:

### `sources/base-system/bluez/monitor/l2cap.h`

- Status: `OK`
- Defines the monitor’s `l2cap_frame` abstraction plus inline parsing helpers and exported L2CAP processing APIs.
- - `struct l2cap_frame`: carries controller index, direction, handle, signaling identity, CID/PSM/channel/mode, data pointer and size.

### `sources/base-system/bluez/monitor/ll.c`

- Status: `OK`
- Decodes BLE Link Layer packets and LL Control PDUs from simulated/air captures: advertising/data packet headers, CRC validation, and detailed LLCP opcode-specific field rendering.
- - Per-access-address CRC context:

### `sources/base-system/bluez/monitor/ll.h`

- Status: `OK`
- Public API for BLE Link Layer and LLCP decode functions.
- - `void ll_packet(uint16_t frequency, const void *data, uint8_t size, bool padded);`

### `sources/base-system/bluez/monitor/lmp.c`

- Status: `OK`
- Decodes BR/EDR Link Manager Protocol packets (standard and escaped opcodes), printing field-level interpretation for pairing, encryption, feature negotiation, power control, AFH, and related procedures.
- - Opcode mapping and dispatch:

### `sources/base-system/bluez/monitor/lmp.h`

- Status: `OK`
- Declares monitor interfaces for LMP packet decoding and decoder coverage introspection.
- - `void lmp_packet(const void *data, uint8_t size, bool padded);`

### `sources/base-system/bluez/monitor/main.c`

- Status: `OK`
- Program entrypoint for `btmon`; parses CLI options, sets monitor filters/modes, initializes subsystems, selects input/output channels, and runs the main loop.
- - CLI/usage:

### `sources/base-system/bluez/monitor/msft.c`

- Status: `OK`
- Vendor-specific decoder for Microsoft HCI extensions: parses MSFT vendor commands, responses, and events, and registers mapping tables consumed by generic vendor decode infrastructure.
- - Command/response/event handlers:

### `sources/base-system/bluez/monitor/msft.h`

- Status: `OK`
- Defines Microsoft vendor extension command/response/event constants and packed payload structures used by monitor decoders.
- - Subcommand IDs:

### `sources/base-system/bluez/monitor/packet.c`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bluez/monitor/packet.c`

### `sources/base-system/bluez/monitor/packet.h`

- Status: `OK`
- Primary monitor packet-layer interface header: filter flags, shared connection/latency structs, and declarations for packet ingestion, formatting, and protocol dispatch helpers.
- - Filter mask definitions: `PACKET_FILTER_SHOW_*`.

### `sources/base-system/bluez/monitor/rfcomm.c`

- Status: `OK`
- Decodes RFCOMM payloads carried over L2CAP (PSM 0x0003), including frame headers, MCC command channel messages, and common control/data negotiation commands.
- - Parsing/bit macros for RFCOMM fields (`GET_LEN8`, `GET_CR`, `GET_PF`, etc.).

### `sources/base-system/bluez/monitor/rfcomm.h`

- Status: `OK`
- Defines RFCOMM protocol constants, header/control structures, and field extraction macros used by the RFCOMM decoder.
- - Frame constants: `RFCOMM_SABM`, `RFCOMM_DISC`, `RFCOMM_UA`, `RFCOMM_DM`, `RFCOMM_UIH`.

### `sources/base-system/bluez/monitor/sdp.c`

- Status: `OK`
- Decodes Service Discovery Protocol PDUs over L2CAP, including nested SDP Data Element sequences and continuation-state reassembly across fragmented query responses.
- - Transaction/continuation tracking:

### `sources/base-system/bluez/monitor/sdp.h`

- Status: `OK`
- Declares the SDP decoder entrypoint for L2CAP payload handling.
- - `void sdp_packet(const struct l2cap_frame *frame);`

### `sources/base-system/bluez/monitor/tty.h`

- Status: `OK`
- Defines framing header for monitor data read from TTY sources, including optional extended header metric IDs.
- - `struct tty_hdr`:

### `sources/base-system/bluez/monitor/vendor.c`

- Status: `OK`
- Default vendor-event fallback handler for monitor: currently outputs raw hexdump for vendor-specific events.
- - `vendor_event(uint16_t manufacturer, const void *data, uint8_t size)`:

### `sources/base-system/bluez/monitor/vendor.h`

- Status: `OK`
- Defines generic vendor decoding descriptor types for command/response/event mapping and declares vendor event fallback API.
- - `struct vendor_ocf`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
