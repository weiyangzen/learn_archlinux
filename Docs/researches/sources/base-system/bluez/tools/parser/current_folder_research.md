# Folder Research: sources/base-system/bluez/tools/parser

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 27
- Recursive files: 27
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/tools/parser/att.c`

- Status: `OK`
- `att.c` decodes Bluetooth ATT (Attribute Protocol) PDUs (mostly GATT-over-ATT) into human-readable traces for BlueZ parser tooling.
- - Opcode/error/UUID constants: `ATT_OP_*`, `ATT_ECODE_*`, `GATT_*` UUID macros.

### `sources/base-system/bluez/tools/parser/avctp.c`

- Status: `OK`
- `avctp.c` decodes AVCTP transport headers and forwards AVRCP payloads when the profile UUID matches remote-control PIDs.
- - Packet type mapper: `pt2str` (Single/Start/Cont/End semantics via header bits).

### `sources/base-system/bluez/tools/parser/avdtp.c`

- Status: `OK`
- `avdtp.c` parses AVDTP signaling and media packet headers, including codec capability blocks for A2DP/VDP streams.
- - Mappers: `si2str` (signal identifier), `pt2str`, `mt2str`, `media2str`, `codec2str`, `vndcodec2str`, `cat2str`.

### `sources/base-system/bluez/tools/parser/avrcp.c`

- Status: `OK`
- `avrcp.c` is a comprehensive AVRCP control + browsing decoder, covering AV/C framing, vendor-dependent PDUs, media player/folder/item metadata, and notification payloads.
- - Large constant space: ctype, subunit, opcode, panel operations, PDU IDs, event IDs, status codes, attribute IDs.

### `sources/base-system/bluez/tools/parser/bnep.c`

- Status: `OK`
- `bnep.c` decodes BNEP frames (PAN profile transport), including control packets, extension headers, and optional Ethernet payload dispatch.
- - Packet/control constants: `BNEP_*` types and extension identifiers.

### `sources/base-system/bluez/tools/parser/bpa.c`

- Status: `OK`
- `bpa.c` parses a compact vendor packet format used when manufacturer-specific HCI vendor data is interpreted as BPA.
- - Convenience macros: `BPA_U8/U16/U32` for endian-safe reads.

### `sources/base-system/bluez/tools/parser/capi.c`

- Status: `OK`
- `capi.c` decodes CAPI 2.0 style control/data messages (including interoperability/facility/manufacturer branches), often used with CMTP transport.
- - Command/subcommand mappers: `cmd2str`, `subcmd2str`.

### `sources/base-system/bluez/tools/parser/cmtp.c`

- Status: `OK`
- `cmtp.c` reassembles segmented CMTP messages and forwards complete CAPI payloads for decode.
- - Reassembly table: `table[TABLE_SIZE]` keyed by `(handle, cid)` and segmented by `bid` (0..15).

### `sources/base-system/bluez/tools/parser/csr.c`

- Status: `OK`
- `csr.c` decodes CSR-specific vendor channels, especially BCCMD/PSKEY traffic and selected debug/LMP relay formats.
- - Access macros: `CSR_U8/U16/U32/S16`.

### `sources/base-system/bluez/tools/parser/ericsson.c`

- Status: `OK`
- `ericsson.c` handles Ericsson-style vendor event framing and forwards embedded LMP content.
- - Entry point: `ericsson_dump`.

### `sources/base-system/bluez/tools/parser/hci.c`

- Status: `OK`
- `hci.c` is the core BlueZ parser for HCI traffic: commands, events, ACL/SCO data, and vendor packets, with broad classic + LE coverage.
- - Large string tables for event names, LE subevents, command groups (`cmd_*_str`), and error code text.

### `sources/base-system/bluez/tools/parser/hcrp.c`

- Status: `OK`
- `hcrp.c` parses Hardcopy Cable Replacement Protocol messages (control channel semantics such as credit and status operations).
- - PID and status mappers: `pid2str`, `status2str`.

### `sources/base-system/bluez/tools/parser/hidp.c`

- Status: `OK`
- `hidp.c` decodes HIDP transaction header nibbles into operation classes and parameters, then emits remaining bytes.
- - Decoders: `type2str`, `result2str`, `operation2str`, `report2str`, `protocol2str`.

### `sources/base-system/bluez/tools/parser/l2cap.c`

- Status: `OK`
- `l2cap.c` parses/reassembles L2CAP traffic, tracks channel state (CID/PSM/mode), decodes signaling commands, and dispatches upper-layer protocols.
- - Reassembly/state tables:

### `sources/base-system/bluez/tools/parser/l2cap.h`

- Status: `OK`
- `l2cap.h` defines constants, bit masks, and packed structs used by `l2cap.c` for signaling/data parsing.
- - Command opcodes: `L2CAP_*` (reject/connect/config/disconnect/info/create/move).

### `sources/base-system/bluez/tools/parser/lmp.c`

- Status: `OK`
- Decodes Bluetooth LMP PDUs for `btmon`-style traces. It prints opcode names, verbose field breakdowns, and tracks legacy pairing message flow to emit correlated pairing material.
- - `pairing_state` + `pairing_data`: state machine across `in_rand`, `comb_key`, `au_rand`, `sres` to reconstruct pairing sequence.

### `sources/base-system/bluez/tools/parser/obex.c`

- Status: `OK`
- Parses OBEX packets over RFCOMM, including command/response correlation, status interpretation, packet fragmentation handling, and header decoding by OBEX header type class.
- - `opcode2str(uint8_t)`: maps OBEX command/response codes (HTTP-like response namespace included).

### `sources/base-system/bluez/tools/parser/parser.c`

- Status: `OK`
- Provides parser runtime core: initialization, lightweight connection/protocol lookup tables, frame reassembly storage, and generic raw/ascii/hex/ext dump primitives.
- - Global `struct parser_t parser`: runtime flags, filters, defaults, and output descriptors.

### `sources/base-system/bluez/tools/parser/parser.h`

- Status: `OK`
- Defines the parser framework contract: frame structure, dump/filter flags, runtime state, inline frame readers, indentation/timestamp formatting, and function prototypes for all protocol decoders.
- - `struct frame`: mutable decode cursor (`ptr`,`len`) plus transport metadata (`handle`,`cid`,`dlci`,`channel`,`ts`, etc.).

### `sources/base-system/bluez/tools/parser/ppp.c`

- Status: `OK`
- Detects and parses PPP-over-RFCOMM payloads, optionally emits `pppdump`-compatible records, performs SLIP-style unescaping, and decodes PPP HDLC framing metadata.
- - `ppp_traffic` static flag: once magic patterns are detected, parser treats stream as PPP.

### `sources/base-system/bluez/tools/parser/rfcomm.c`

- Status: `OK`
- Parses RFCOMM frames, decodes multiplexer control channel (MCC) commands, tracks DLCI/channel metadata, and dispatches RFCOMM data channels to higher protocols (OBEX/PPP/SAP) based on SDP-derived mappings.
- - `GET_DLCI(addr)`: computes DLCI from address bitfields.

### `sources/base-system/bluez/tools/parser/rfcomm.h`

- Status: `OK`
- Defines RFCOMM constants, control/message codes, bit-manipulation macros, and packed struct layouts for RFCOMM frames plus MCC command payloads, with endian-specific bitfield variants.
- - Core constants: `RFCOMM_PSM`, control field values (`SABM`, `UA`, `DM`, `DISC`, `UIH`, `UI`).

### `sources/base-system/bluez/tools/parser/sap.c`

- Status: `OK`
- Decodes Bluetooth SIM Access Profile (SAP) messages and their parameter TLVs, including status/result/transport interpretation and parameter padding handling.
- - SAP message IDs (`SAP_CONNECT_REQ` ... `SAP_SET_TRANSPORT_PROTOCOL_RESP`).

### `sources/base-system/bluez/tools/parser/sdp.c`

- Status: `OK`
- Implements SDP PDU decoding, including data-element grammar parsing, UUID/attribute name resolution, continuation-state reassembly, and protocol descriptor extraction used to map RFCOMM/L2CAP traffic to higher protocols.
- - SDP PID constants (`SDP_SERVICE_SEARCH_REQ`, `SDP_SERVICE_ATTR_RSP`, etc.) and `sdp_pdu_hdr`.

### `sources/base-system/bluez/tools/parser/sdp.h`

- Status: `OK`
- Defines SDP assigned-number constants used by the parser: protocol UUIDs, service class UUIDs, and attribute IDs.
- - Protocol UUID constants (`SDP_UUID_RFCOMM`, `SDP_UUID_OBEX`, `SDP_UUID_L2CAP`, etc.).

### `sources/base-system/bluez/tools/parser/smp.c`

- Status: `OK`
- Decodes Bluetooth LE Security Manager Protocol (SMP) command PDUs, including pairing parameters, key material containers, failure reasons, and identity/signing information.
- - Command codes (`SMP_CMD_*`) and helper mappers (`smpcmd2str`, `smpio2str`, `smpreason2str`).

### `sources/base-system/bluez/tools/parser/tcpip.c`

- Status: `OK`
- Provides lightweight ARP and IP packet pretty-printing utilities for payloads tunneled through Bluetooth profiles (for example PAN/BNEP flows), then delegates remaining bytes to raw dump.
- - `arp_dump(...)`: prints source/target MAC+IPv4 info using `struct ether_arp` and `getnameinfo`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
